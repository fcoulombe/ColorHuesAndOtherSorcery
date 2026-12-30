# What is Point Sampling? — sources

Governing sources (per the approved draft's Draft facts,
files/doc-review/ep94-point-sampling-script-draft-2026-12-20.md):

- Wikipedia, "Texture filtering" — the need for filtering;
  magnification vs minification; a pixel does not usually
  correspond directly to one texel; even at matched size a
  pixel may cover parts of up to four neighboring texels;
  insufficient filtering shows as blockiness, jaggies,
  shimmering. § Nearest-neighbor interpolation: "simply uses
  the color of the texel closest to the pixel center";
  artifacts are blockiness during magnification and aliasing
  and shimmering during minification; fast during
  magnification, but during minification the memory stride
  "can often be less efficient than MIP-mapping due to the
  lack of spatially coherent texture access and cache-line
  reuse" (beat 4's twist, mechanics withheld).
- Wikipedia, "Nearest-neighbor interpolation" — the method
  itself: also known as proximal interpolation or, in some
  contexts, point sampling; selects the value of the nearest
  point, considers no neighbors, yields a piecewise-constant
  interpolant; the Voronoi-diagram connection.
- Episode 13 (produced script): the Vulkan sampler YCbCr
  conversion rebuilds missing chroma "nearest or linear" —
  beat 2's backward reference, verified against the produced
  script.
- Episode 8 (produced script): "Data textures are not
  colors" — beat 3's label-texture argument is its
  sampling-side companion.

Honored hedges / withholdings from the draft: point sampling's
failures are described as artifacts (blocks, shimmer, sparkle,
crawling) and NEVER named anti-aliasing — the phenomenon and
the name belong to Episode 99 (François's section ruling);
percentage-closer filtering is out of scope and unmentioned;
the zero-order-hold name is withheld; the pixel-art claim is
recorded in the draft as practice, not as a sourced fact.
