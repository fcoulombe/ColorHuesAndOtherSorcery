# Episode 19 — What is RGBM? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder,
Episode 19 in the 27-episode order (Dec 3, 2026), in the
HDR arc after Dolby Vision (17) and paired with BC6H (19); no
narration recorded, no clips built.

Written Dec 3, 2026 to the owner's direction of the same day. This is
one of a pair of focused episodes — with "What is BC6H?" — that
replaced a single broad "HDR textures" draft, per the owner's scope
change. The spine of this episode is the trick itself: an ordinary
eight-bit texture made to carry HDR by dividing the color by a
shared multiplier and parking that multiplier in the alpha channel.

Continuity: Episode 6 (dynamic range, transfer functions, tone
mapping) taught what HDR values are and why they exceed one; Episode
8 (What is an sRGB texture?) taught hardware decode at sampling;
Episode 14 covers HDR and P Q. This episode leans on all three and
re-teaches none of them; it needs no pointer beat — the problem it
solves is stated in its own first lines.

Spoken-text rules applied: plain speakable narration, series tone.
Format names (RGBM, RGBE) are spoken as names, as spaced letters for
the voice; their expansions and the decode formula are carried by
the on-screen text listed in the visual notes. Target: ~600–680
words, ~4–4.5 minutes at the series' narration pace. Beat headers
below are planning aids for this draft only — they never reach the
screen; the on-screen subsection titles come from the manuscript.

## Beat 1 — HDR in an eight-bit texture (clip: beat1.mp4)
"Here is a familiar problem. You have HDR data — a lightmap, a reflection probe, something with real brightness in it, values well past one. And the hardware in front of you offers you an ordinary eight-bit texture and nothing else: no half floats, no HDR block compression. Eight bits per channel stops at one. Everything brighter clips. The trick this episode is named after is a way of smuggling that brightness through anyway. You divide the color by a single multiplier before you store it, which pulls the values down into the range an eight-bit texture can hold. And the multiplier itself goes into the one channel you were not using: alpha. At sampling, the shader reads the multiplier back out of alpha and multiplies once, and the original brightness is restored. Four eight-bit channels, carrying light far beyond one."

Visual: an HDR lightmap thumbnail with a brightness readout climbing past 1 (values like 6.0 and 24.0 light up) runs into an eight-bit texture drawn as a wall and clips flat white. Then the divide animates: the value bar shrinks down into the storable range as a multiplier chip peels off the color and slides into the texel's alpha slot; the texel is drawn as four channels, R, G, B, and the chip landing in A. At the sampler the chip pops back out, one multiply flashes, and the brightness bar springs back to full height. On-screen title: "HDR in an eight-bit texture".

## Beat 2 — The shared multiplier (clip: beat2.mp4)
"The idea is older than it sounds. The Radiance image format did it first, with R G B E: three eight-bit channels of color, and the fourth byte holding a shared exponent — a single power of two that scales all three channels back up at decode. R G B M keeps the shape and swaps the exponent for a multiplier. The stored color is the true color divided by that multiplier, and alpha holds the multiplier itself, scaled against a maximum you choose. Decode is one multiply: color out equals the stored color times alpha times that maximum. And the maximum is a dial. Turn it up and the texture can hold brighter light — but the same two hundred and fifty-six steps now stretch across a wider range, and smooth dark gradients break into bands. Turn it down and the steps stay fine, but bright values clip sooner. One more thing the sharing buys you: because all three channels are divided by the same number, their proportions never change. The brightness is compressed. The hue is untouched."

Visual: two format cards side by side — RGBE (three color bytes plus a shared-exponent tile marked E) morphs into RGBM as the E tile flips over to M. Beneath, the decode formula as on-screen text: "color = stored × (alpha × max)". Then the dial: a slider marked "maximum range" sweeps up and a brightness ceiling line rises while a smooth dark ramp below it breaks into visible bands; it sweeps back down, the bands melt smooth, and the ceiling drops until the brightest values clip. Along the bottom, a hue strip changes brightness only — its hue never moves as the multiplier sweeps. On-screen title: "The shared multiplier".

## Beat 3 — Filtering the wrong numbers (clip: beat3.mp4)
"Now the honest flaw, and it is built into the trick. Texture filtering does not know any of this is happening. When the hardware bilinearly filters the texture, it averages the stored values: the encoded colors and the encoded multipliers, separately. But the average of two encoded colors is not the encoding of the average light. Two neighbouring texels with different multipliers decode to very different brightnesses, and averaging them before the decode lands somewhere that is neither. Where does it show? Exactly where the brightness changes fastest: high-contrast edges. A bright lightmap texel beside a dark one bleeds the wrong color across the boundary — a fringe that is too bright, or a halo that is too dark, and mipmaps inherit the same error at every level. The data R G B M usually carries is soft — lightmaps, probes, gentle gradients — which is why the flaw is survivable. But it never goes away. You are filtering numbers that are not light, and the edges know."

Visual: a bright texel and a dark texel side by side, each showing its stored color and its multiplier; a bilinear kernel straddles their shared edge. The hardware path animates first: the stored numbers average on screen (the arithmetic shown on the encoded values), the averaged texel decodes, and out comes a fringe pixel in a plainly wrong color, glowing against the edge. Beside it, the correct path — decode both texels first, then average the light — produces the true in-between value. The two results sit next to each other, wrong and right, before the wrong one is stamped as the price of the trick. On-screen title: "Filtering the wrong numbers".

## Beat 4 — Where it earns its keep (clip: beat4.mp4)
"So where does R G B M actually get used? Wherever the data is HDR and the hardware budget is not. Lightmaps are the classic case: baked lighting with real range in it, shipped to machines that may only have eight-bit textures. Light probes and reflection probes travel in it for the same reason. And it had a long career in mobile H D R, on phones and tablets whose G P Us lacked half-float textures, or charged too much for them, and had no HDR block compression at all. That is R G B M's place in the family. It is not a format the hardware understands — the hardware sees an ordinary eight-bit texture and an alpha channel. The HDR-ness lives entirely in a convention between the encoder and one multiply in your shader. When the hardware offers you real HDR storage, you take it. R G B M is the trick you keep for when it does not."

Visual: three scene cards build up one by one — a baked lightmap washing across a wall, a chrome reflection-probe sphere mirroring a room, a phone rendering an HDR bloom pass — each stamped "eight-bit textures only". To the side, an RGBM texel stands next to a half-float texel and a BC6H block, the other two greyed out behind a "not available here" bar. The RGBM texel stays lit. On-screen title: "Where it earns its keep".

---

Draft facts, for the record: RGBE is Greg Ward's encoding from the
Radiance rendering system and its .hdr picture format — three
eight-bit mantissas and one shared exponent byte. RGBM replaces the
exponent with a plain multiplier and was popularised in the mobile
era (engine and SDK lightmap/probe encodings, notably Unity's); the
maximum range is a per-texture choice made at encode time. None of
that bookkeeping is in the spoken text except where it serves the
story.
