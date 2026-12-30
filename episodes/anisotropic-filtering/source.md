# What is Anisotropic Filtering? — sources

Governing sources (per the approved draft's Draft facts,
files/doc-review/ep98-anisotropic-filtering-script-draft-2026-12-20.md):

- Wikipedia, "Anisotropic filtering" (base) with "Texture filtering", § Anisotropic filtering, and "Mipmap" (anisotropic section) as seconds — the isotropic failure at oblique angles; probes laid along the footprint's long axis, each probe typically itself a trilinear mip sample; footprint assembly; the degree of anisotropy as a maximum ratio (4:1 sharpens beyond 2:1); diminishing returns with highly oblique pixels generally under 10% of the frame; sixteen trilinear probes = 128 stored-texture samples; a standard user-adjustable setting since the late 1990s. The 16× ceiling traces to the API specifications (Direct3D MaxAnisotropy 16; OpenGL EXT_texture_filter_anisotropic), flagged in the draft as the one hard number the Wikipedia base does not itself state.

Honored hedges / withholdings from the draft: ripmaps are NEVER suggested as stored rectangular mip chains (the article's own caption disowns that illustration) — the narration follows the Implementation account of on-the-fly probes; summed-area tables (Crow 1984) are withheld by decision; Alvy Ray Smith's "a pixel is not a little square" is Episode 99's to make and is not front-run; beat 3's driver-forcing claim is recorded in the draft as standard practice. The closing line is the section's single permitted forward gesture and names no technique.
