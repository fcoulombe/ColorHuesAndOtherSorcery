# What is Mipmapping? — sources

Governing sources (per the approved draft's Draft facts,
files/doc-review/ep96-mipmapping-script-draft-2026-12-20.md):

- Wikipedia, "Mipmap" (base; governed by its reference [1]: Lance Williams, "Pyramidal Parametrics", SIGGRAPH 1983) — mip = multum in parvo; each level half the previous in each direction; the 256 example's eight smaller levels; successive averaging as the simplest generator; the memory sum 1/4 + 1/16 + 1/64 + … = 1/3, i.e. 33% more memory; the 40×40 patch served by the 32×32 level or a 64/32 blend. "Texture filtering", § Mipmapping and § Nearest-neighbor with mipmapping for the cache-coherency win. The derivative-based level selection is recorded in the draft as specification knowledge (OpenGL / Vulkan λ), stated only at the level the specs guarantee.

Honored hedges / withholdings from the draft: the first-patent claim (Yan, Szabo and Chen, 1983) is NOT narrated — Williams and the paper only, per the section mapping; the pyramid is called "pre-averaged" / "prefiltered" and never "anti-aliased" (the name belongs to Episode 99); non-power-of-two textures and ripmaps are not narrated (ripmaps belong to Episode 98's facts); "sixty-five thousand" is the draft's spoken rounding of 65,536.
