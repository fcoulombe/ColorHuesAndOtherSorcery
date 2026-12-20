# Episode 23 — What is BC6H?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 23 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 23. HDR-arc episode: the second of the owner's
Dec 3, 2026 pair of focused HDR-texture episodes (with Episode 22,
"What is RGBM?"), sitting after RGBM and before Episode 34 (What is
Light and Perception?). 29-episode order, Dec 4, 2026. Script is the
owner-approved draft of Dec 3, 2026
(files/doc-review/ep-bc6h-script-draft-2026-12-03.md — its header's
"Episode 20" is the pre-renumbering number), used verbatim;
production approved by the owner Dec 4, 2026. Narration 643 words,
4 beats, assembled at atempo 0.92. "B C six H", "B C seven",
"B P T C", "H D R" and "L D R" are letter-spaced for the TTS voice;
panels.py carries the display version for captions (BC6H / BC7 /
BPTC / HDR / LDR). The API spellings
(VK_FORMAT_BC6H_UFLOAT_BLOCK / VK_FORMAT_BC6H_SFLOAT_BLOCK) and the
bit arithmetic (128 bits per 4x4 block = 8 bits per pixel) are
carried by the on-screen text in the clips only; they are never
spoken. Spoken anchors: half-float range tops out at 65,504;
uncompressed half float costs eight bytes per pixel, BC6H one byte
per pixel.

## Beat 1 — A format built for HDR (clip: beat1.mp4)
"When HDR data deserves better than a trick, it gets a format of its own. B C six H is block compression built for HDR, from the same B P T C family as B C seven. Like every block format, it does not store pixels one by one. It stores the texture in four-by-four blocks, and each block costs a hundred and twenty-eight bits — eight bits per pixel, exactly what an ordinary eight-bit texture costs. The difference is what those bits mean. B C six H stores linear values across the half-float range: real light, from zero up to the top of half float, no transfer curve, no encoding trick. It comes in two modes. Unsigned half, for light and colour, which never go below zero. And signed half, for data that can. Either way, what comes out of the sampler is light, ready for the pipeline."

## Beat 2 — How the block works (clip: beat2.mp4)
"How do you fit sixteen HDR pixels into a hundred and twenty-eight bits? The block does not store the pixels. It stores a recipe for rebuilding them. Each block carries endpoints — a pair of half-float colours that anchor a little gradient — and for every pixel, a small index saying where along that gradient it sits. Read a pixel, and the hardware blends the endpoints by that pixel's weight. One gradient is not always enough, so blocks can split into partitions: two regions inside the same block, each with its own endpoints, so a hard edge running through the block stays hard instead of smearing into the gradient. It is lossy — sixteen arbitrary pixels will not survive the trip exactly — but the endpoints are half floats, so the recipe is a precise one, and in practice the quality is high. And the decode costs you nothing: like every block format, it happens in the texture unit, at sampling, for free. What the filter averages afterwards is decoded, linear light — so filtering is right, too."

## Beat 3 — Where BC6H lives (clip: beat3.mp4)
"This is the standard compressed home for HDR data on desktop and console. Environment maps are the headline use: a captured sky or a rendered surrounding, all highlights and sun discs, stored at a byte per pixel instead of the eight bytes per pixel an uncompressed half-float texture would cost — and sampled constantly, from every reflective surface, so the bandwidth saving matters as much as the memory. H D R lightmaps live here too, and HDR source textures generally: anything authored in linear light that has to ship in a game or an application. One absence to know: there is no alpha channel. B C six H is colour only. Alpha belongs to B C seven, the family's L D R member, and HDR data that truly needs an alpha channel goes elsewhere — usually plain half float. Within its job, though, nothing about B C six H is a compromise you manage. You compress, you sample, you get light."

## Beat 4 — Compression, or a trick (clip: beat4.mp4)
"Which brings the comparison this pair of episodes is really about. B C six H and R G B M solve the same problem — HDR data, limited bits — from opposite ends. B C six H is a real format: the hardware knows it, decompresses it at sampling, filters the decoded light correctly, and asks nothing of your shader. Its values are linear light from the start; there is no dial to tune and no decode to write. R G B M is what you reach for when none of that is on offer — when the hardware gives you an ordinary eight-bit texture and an alpha channel and wishes you luck. One is compression. The other is a trick. If your platform has B C six H, and on desktop and console it does, the trick retires: your HDR textures live in a format that treats them as light all the way through."
