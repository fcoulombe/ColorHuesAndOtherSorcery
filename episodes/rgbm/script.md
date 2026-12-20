# Episode 22 — What is RGBM?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 22 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 22. HDR-arc episode in the RGBM / BC6H pair
(owner direction, Dec 3, 2026), sitting after Episode 19 (What is
Dolby Vision?) and before Episode 23 (What is BC6H?). 29-episode
order, Dec 4, 2026. Script is the owner-approved draft of Dec 3,
2026 (files/doc-review/ep-rgbm-script-draft-2026-12-03.md; the
draft's header still calls it "Episode 19" — that is
pre-renumbering; the settled number is 22 and the settled slug is
rgbm), used verbatim; production approved by the owner
Dec 4, 2026. Narration 649 words, 4 beats, assembled at atempo
0.92. "R G B M", "R G B E", "H D R" and "G P Us" are letter-spaced
for the TTS voice; panels.py carries the display version for
captions (RGBM / RGBE / HDR / GPUs). The decode formula
(colour = stored x (alpha x max)) and the format history are
carried by the on-screen text in the clips only where the draft's
visual notes put them; the spoken text stays exactly as drafted.

## Beat 1 — HDR in an eight-bit texture (clip: beat1.mp4)
"Here is a familiar problem. You have HDR data — a lightmap, a reflection probe, something with real brightness in it, values well past one. And the hardware in front of you offers you an ordinary eight-bit texture and nothing else: no half floats, no HDR block compression. Eight bits per channel stops at one. Everything brighter clips. The trick this episode is named after is a way of smuggling that brightness through anyway. You divide the colour by a single multiplier before you store it, which pulls the values down into the range an eight-bit texture can hold. And the multiplier itself goes into the one channel you were not using: alpha. At sampling, the shader reads the multiplier back out of alpha and multiplies once, and the original brightness is restored. Four eight-bit channels, carrying light far beyond one."

## Beat 2 — The shared multiplier (clip: beat2.mp4)
"The idea is older than it sounds. The Radiance image format did it first, with R G B E: three eight-bit channels of colour, and the fourth byte holding a shared exponent — a single power of two that scales all three channels back up at decode. R G B M keeps the shape and swaps the exponent for a multiplier. The stored colour is the true colour divided by that multiplier, and alpha holds the multiplier itself, scaled against a maximum you choose. Decode is one multiply: colour out equals the stored colour times alpha times that maximum. And the maximum is a dial. Turn it up and the texture can hold brighter light — but the same two hundred and fifty-six steps now stretch across a wider range, and smooth dark gradients break into bands. Turn it down and the steps stay fine, but bright values clip sooner. One more thing the sharing buys you: because all three channels are divided by the same number, their proportions never change. The brightness is compressed. The hue is untouched."

## Beat 3 — Filtering the wrong numbers (clip: beat3.mp4)
"Now the honest flaw, and it is built into the trick. Texture filtering does not know any of this is happening. When the hardware bilinearly filters the texture, it averages the stored values: the encoded colours and the encoded multipliers, separately. But the average of two encoded colours is not the encoding of the average light. Two neighbouring texels with different multipliers decode to very different brightnesses, and averaging them before the decode lands somewhere that is neither. Where does it show? Exactly where the brightness changes fastest: high-contrast edges. A bright lightmap texel beside a dark one bleeds the wrong colour across the boundary — a fringe that is too bright, or a halo that is too dark, and mipmaps inherit the same error at every level. The data R G B M usually carries is soft — lightmaps, probes, gentle gradients — which is why the flaw is survivable. But it never goes away. You are filtering numbers that are not light, and the edges know."

## Beat 4 — Where it earns its keep (clip: beat4.mp4)
"So where does R G B M actually get used? Wherever the data is HDR and the hardware budget is not. Lightmaps are the classic case: baked lighting with real range in it, shipped to machines that may only have eight-bit textures. Light probes and reflection probes travel in it for the same reason. And it had a long career in mobile H D R, on phones and tablets whose G P Us lacked half-float textures, or charged too much for them, and had no HDR block compression at all. That is R G B M's place in the family. It is not a format the hardware understands — the hardware sees an ordinary eight-bit texture and an alpha channel. The HDR-ness lives entirely in a convention between the encoder and one multiply in your shader. When the hardware offers you real HDR storage, you take it. R G B M is the trick you keep for when it does not."

