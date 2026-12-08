# Episode 21 — source note

The episode's source is the owner-approved script draft of
Dec 3, 2026 (files/doc-review/ep-bc6h-script-draft-2026-12-03.md —
its header's "Episode 20" is the pre-renumbering number), used
verbatim as the narration in script.md. The episode is the second
of the owner's pair of focused HDR-texture episodes: where
Episode 20 (RGBM) is a trick for hardware that only gives you
eight bits, BC6H is the grown-up answer — the block compression
format built for HDR, compressing linear light directly.
Continuity: Episode 6 (dynamic range) taught what HDR values are;
Episode 8 (sRGB texture) taught hardware decode at sampling —
BC6H's decode is the same kind of free, fixed-function step;
Episode 15 covers HDR and PQ. This episode leans on all three and
re-teaches none of them. The manuscript's HDR material supports
the survey treatment; the deep-dive here follows the draft's
facts.

Draft facts, for the record: BC6H is the BPTC family's HDR member
(BC7 is the eight-bit member); in Direct3D it is
DXGI_FORMAT_BC6H_UF16 / DXGI_FORMAT_BC6H_SF16, in Vulkan
VK_FORMAT_BC6H_UFLOAT_BLOCK / VK_FORMAT_BC6H_SFLOAT_BLOCK (BC
support is a device feature in Vulkan, universal on desktop and
console). Blocks are 4x4 texels at 128 bits per block = 8 bits per
pixel — the same cost as an ordinary eight-bit texture, against
eight bytes per pixel for uncompressed half float. Values are
linear half floats (unsigned UF16 or signed SF16; half float tops
out at 65,504), no transfer curve. The full spec defines fourteen
modes trading endpoint precision and partitions; the narration
stays at the speakable level — endpoints, indices, two-region
partitions — and the mode table is bookkeeping, not story. BC6H
has no alpha channel; alpha belongs to BC7. Headline uses:
environment maps, HDR lightmaps, HDR source textures generally.
