# What is Trilinear Filtering? — sources

Governing sources (per the approved draft's Draft facts,
files/doc-review/ep97-trilinear-filtering-script-draft-2026-12-20.md):

- Wikipedia, "Texture filtering", § Trilinear filtering (base; no standalone article) — the remedy for the abrupt quality change at mip boundaries; bilinear lookups on the two closest levels, linearly interpolated; closer than level 0 it reverts to bilinear. Seconded by "Mipmap", Mechanism. The sampler menu is specification fact (Khronos): OpenGL's GL_NEAREST / GL_LINEAR × GL_*_MIPMAP_* constants (GL_LINEAR_MIPMAP_LINEAR is trilinear — spoken in the narration as "linear mipmap linear") and Vulkan's VkFilter × VkSamplerMipmapMode split. Beat 4's footprint argument is anchored in "Anisotropic filtering", Comparison, and "Texture filtering", § Anisotropic filtering.

Honored hedges / withholdings from the draft: "three linears" counts blend operations, not polynomial degree (the diagonal subtlety from Episode 95 is inherited, not re-litigated); the fractional level is the specifications' level-of-detail parameter, recorded as spec knowledge; the mixed mode (nearest within levels, linear between) is implied by the menu but never named; beat 3's games-menu claim is recorded in the draft as period practice, not as a sourced fact.
