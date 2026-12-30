# Episode 20 — What is BC6H? — SCRIPT DRAFT (Dec 3, 2026)

DRAFT for the owner's approval. Not yet produced: no episode folder,
Episode 20 in the 27-episode order (Dec 3, 2026), in the
HDR arc after RGBM (18); no narration recorded, no clips built.

Written Dec 3, 2026 to the owner's direction of the same day, with
his one-word emphasis: BC6H gets proper coverage here, not a
name-drop. This is one of a pair of focused episodes — with "What is
RGBM?" — that replaced a single broad "HDR textures" draft, per the
owner's scope change. Where RGBM is a trick for hardware that only
gives you eight bits, this episode is the grown-up answer: the block
compression format built for HDR, compressing linear light directly.

Continuity: Episode 6 (dynamic range, transfer functions, tone
mapping) taught what HDR values are; Episode 8 (What is an sRGB
texture?) taught hardware decode at sampling — BC6H's decode is the
same kind of free, fixed-function step; Episode 14 covers HDR and
P Q. This episode leans on all three and re-teaches none of them.

Spoken-text rules applied: plain speakable narration, series tone.
The format name is spoken as a name ("B C six H"); the API spellings
(VK_FORMAT_BC6H_UFLOAT_BLOCK / VK_FORMAT_BC6H_SFLOAT_BLOCK) and the
bit arithmetic are carried by the on-screen text listed in the
visual notes. Target: ~600–680 words, ~4–4.5 minutes at the series'
narration pace. Beat headers below are planning aids for this draft
only — they never reach the screen; the on-screen subsection titles
come from the manuscript.

## Beat 1 — A format built for HDR (clip: beat1.mp4)
"When HDR data deserves better than a trick, it gets a format of its own. B C six H is block compression built for HDR, from the same B P T C family as B C seven. Like every block format, it does not store pixels one by one. It stores the texture in four-by-four blocks, and each block costs a hundred and twenty-eight bits — eight bits per pixel, exactly what an ordinary eight-bit texture costs. The difference is what those bits mean. B C six H stores linear values across the half-float range: real light, from zero up to the top of half float, no transfer curve, no encoding trick. It comes in two modes. Unsigned half, for light and color, which never go below zero. And signed half, for data that can. Either way, what comes out of the sampler is light, ready for the pipeline."

Visual: two copies of the same HDR texture side by side with price tags — the half-float one at eight bytes per pixel, the BC6H one at one byte per pixel. The BC6H copy zooms in until its grid of four-by-four blocks is visible. A value ramp runs from zero up to the top of half float (on-screen: 65,504) and stays a straight, even ramp — no curve is drawn on it. The two API spellings appear as on-screen text: VK_FORMAT_BC6H_UFLOAT_BLOCK and VK_FORMAT_BC6H_SFLOAT_BLOCK, with "128 bits per 4×4 block = 8 bits per pixel" beneath. On-screen title: "A format built for HDR".

## Beat 2 — How the block works (clip: beat2.mp4)
"How do you fit sixteen HDR pixels into a hundred and twenty-eight bits? The block does not store the pixels. It stores a recipe for rebuilding them. Each block carries endpoints — a pair of half-float colors that anchor a little gradient — and for every pixel, a small index saying where along that gradient it sits. Read a pixel, and the hardware blends the endpoints by that pixel's weight. One gradient is not always enough, so blocks can split into partitions: two regions inside the same block, each with its own endpoints, so a hard edge running through the block stays hard instead of smearing into the gradient. It is lossy — sixteen arbitrary pixels will not survive the trip exactly — but the endpoints are half floats, so the recipe is a precise one, and in practice the quality is high. And the decode costs you nothing: like every block format, it happens in the texture unit, at sampling, for free. What the filter averages afterwards is decoded, linear light — so filtering is right, too."

Visual: one four-by-four block magnified to fill the frame. Two endpoint swatches appear at either end of a gradient bar; the sixteen pixels light up one at a time, each showing its small index number and snapping to its blend point along the gradient. Then a partition line cuts diagonally through the block: each region grows its own endpoint pair, and a hard edge that was smearing across the gradient snaps sharp. On-screen text: "endpoints + per-pixel indices" and "partitions: two regions, two gradients". On-screen title: "How the block works".

## Beat 3 — Where BC6H lives (clip: beat3.mp4)
"This is the standard compressed home for HDR data on desktop and console. Environment maps are the headline use: a captured sky or a rendered surrounding, all highlights and sun discs, stored at a byte per pixel instead of the eight bytes per pixel an uncompressed half-float texture would cost — and sampled constantly, from every reflective surface, so the bandwidth saving matters as much as the memory. H D R lightmaps live here too, and HDR source textures generally: anything authored in linear light that has to ship in a game or an application. One absence to know: there is no alpha channel. B C six H is color only. Alpha belongs to B C seven, the family's L D R member, and HDR data that truly needs an alpha channel goes elsewhere — usually plain half float. Within its job, though, nothing about B C six H is a compromise you manage. You compress, you sample, you get light."

Visual: a reflective sphere samples an environment map of a bright sky; the map's size readout ticks down from the half-float cost to the BC6H cost while the reflections stay put. Two more cards join it: an HDR lightmap and a generic HDR source texture, each stamped "linear light, compressed". Then an alpha slot slides in beside the BC6H block and is crossed out; a BC7 card takes the alpha instead, marked as the family's eight-bit member. On-screen title: "Where BC6H lives".

## Beat 4 — Compression, or a trick (clip: beat4.mp4)
"Which brings the comparison this pair of episodes is really about. B C six H and R G B M solve the same problem — HDR data, limited bits — from opposite ends. B C six H is a real format: the hardware knows it, decompresses it at sampling, filters the decoded light correctly, and asks nothing of your shader. Its values are linear light from the start; there is no dial to tune and no decode to write. R G B M is what you reach for when none of that is on offer — when the hardware gives you an ordinary eight-bit texture and an alpha channel and wishes you luck. One is compression. The other is a trick. If your platform has B C six H, and on desktop and console it does, the trick retires: your HDR textures live in a format that treats them as light all the way through."

Visual: a two-column comparison builds itself row by row. Left column, BC6H: "hardware decompresses at sampling", "filtering averages decoded light", "nothing in your shader". Right column, RGBM: "an ordinary eight-bit texture", "multiplier parked in alpha", "one multiply in your shader — and filtering runs on encoded values". Beneath, a platform strip: desktop and console tick the BC6H column; hardware with only eight-bit formats ticks the RGBM column. On-screen title: "Compression, or a trick".

---

Draft facts, for the record: BC6H is the BPTC family's HDR member
(BC7 is the eight-bit member); in Direct3D it is
DXGI_FORMAT_BC6H_UF16 / DXGI_FORMAT_BC6H_SF16, in Vulkan
VK_FORMAT_BC6H_UFLOAT_BLOCK / VK_FORMAT_BC6H_SFLOAT_BLOCK (BC
support is a device feature in Vulkan, universal on desktop and
console). The full spec defines fourteen modes trading endpoint
precision and partitions; the narration stays at the speakable
level — endpoints, indices, two-region partitions — and the mode
table is bookkeeping, not story.
