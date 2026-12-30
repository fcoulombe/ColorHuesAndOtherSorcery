# Source anchors — What is Alpha-to-Coverage? (Ep112)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026):

- **OpenGL 4.5 Specification, §17.3.3 (multisample fragment
  operations)** — the governing definition the episode rests on:
  "If SAMPLE_ALPHA_TO_COVERAGE is enabled, a temporary coverage
  value is generated where each bit is determined by the alpha value
  at the corresponding sample location. The temporary coverage value
  is then ANDed with the fragment coverage value to generate a new
  fragment coverage value. … No specific algorithm is required for
  converting the sample alpha values to a temporary coverage value.
  It is intended that the number of 1's in the temporary coverage be
  proportional to the set of alpha values for the fragment, with all
  1's corresponding to the maximum of all alpha values, and all 0's
  corresponding to all alpha values being 0. The alpha values used
  to generate a coverage value are clamped to the range [0; 1]. It
  is also intended that the algorithm be pseudo-random in nature, to
  avoid image artifacts due to regular coverage sample locations.
  The algorithm can and probably should be different at different
  pixel locations." → beats 2's mask / proportion / AND-with-
  geometry account, and beat 2's "No specification dictates which
  samples are chosen. The guarantees are only the count."
- **Microsoft Direct3D 11 documentation, "Configuring Blending
  Functionality — Alpha-To-Coverage"** (learn.microsoft.com): "Alpha-
  to-coverage is a multisampling technique that is most useful for
  situations such as dense foliage where there are several
  overlapping polygons that use alpha transparency to define edges
  within the surface." The runtime "converts the .a component
  (alpha) of output register SV_Target0 from the pixel shader to an
  n-step coverage mask (given an n-sample RenderTarget)" and ANDs it
  with the primitive's typical sample coverage. "Graphics hardware
  doesn't precisely specify exactly how it converts … except that
  alpha of 0 (or less) must map to no coverage and alpha of 1 (or
  greater) must map to full coverage … As alpha goes from 0 to 1,
  the resulting coverage should generally increase monotonically.
  However, hardware might perform area dithering to provide some
  better quantization of alpha values at the cost of spatial
  resolution and noise." And: "Alpha-to-coverage is also
  traditionally used for screen-door transparency or defining
  detailed silhouettes for otherwise opaque sprites." → beat 2's
  n-step levels and dither, beat 3's screen-door kinship (the
  primary source makes the connection itself), beat 3's foliage /
  fences use cases, beat 4's "cost of spatial resolution and noise"
  framing.
- **The MSAA model of Ep111** (itself anchored in the OpenGL
  multisample specification, see episodes/msaa/source.md): one
  shading per pixel, per-sample coverage and depth, the shading
  written to covered samples only, the resolve averaging samples
  into the displayed pixel. Alpha-to-coverage inherits all of it —
  beat 1's premise is Ep111 beat 4's own alpha-test confession
  ("the cut is decided per pixel — every sample survives or none —
  and its edge gets no blend at all"), quoted back deliberately.
  Beat 3's order-independence follows from per-sample depth:
  covered samples are depth-tested and written like opaque
  geometry, so overlapping cutouts resolve sample by sample with
  no draw-order dependence. Beat 4's two-layer line is the same
  mechanism stated as its limit: the layers divide the samples by
  depth rather than compositing by the blending equation — an
  approximation that improves as the sample count climbs.
- **Quantization arithmetic** (beat 4): an n-sample target yields
  an n-step mask, i.e. n+1 coverage levels — 4 samples give 0,
  1/4, 1/2, 3/4, 1 ("five alphas"). Direct consequence of the
  n-step mask in both specifications above.
- **Withheld:** vendor pattern tables and any claim that one API
  pins the dither pattern down (both specifications deliberately
  leave the conversion open — the episode teaches exactly that);
  the technique's origin dates and first hardware (no primary
  source consulted states them cleanly, so the script makes no
  origin claim); alpha-to-one and shader-output coverage masks
  (SV_Coverage / gl_SampleMask) — adjacent machinery, not this
  episode's subject; centroid sampling.
