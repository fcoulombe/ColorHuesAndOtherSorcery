# Claim audit — Ep102 "What is Mitchell Filtering?" (mitchell-filtering)

Written Dec 26, 2026, BEFORE recording, per the series rule: every
claim in the narration checked against a primary source, or measured
from the episode's own pixels with the method stated. The insert
pass (Mitchell + Lanczos after Anisotropic Filtering) was
commissioned by the owner the same day.

## Primary sources

1. **Mitchell & Netravali, "Reconstruction Filters in Computer
   Graphics," SIGGRAPH 1988** (Proc. 15th annual conference on
   Computer graphics and interactive techniques, Computer Graphics
   22(4), pp. 221–228). Read in full (text extract) for this audit.
2. **PBRT, Pharr, Jakob & Humphreys, Physically Based Rendering**
   (3rd ed. online), §7.8 "Image Reconstruction" + the pbrt
   `mitchell.cpp` source (parameter defaults).
3. **ffmpeg libswscale documentation** (ffmpeg.org/ffmpeg-scaler.html).
4. **ImageMagick command-line options documentation** (-filter page).
5. **mpv manual** (scaler entries) — consulted, not narrated for this
   episode.
6. Episode measurements: `/tmp/kernel_lab*.py` runs of Dec 26, 2026 —
   the true family formula and the true Lanczos formula applied to
   this episode's own plates (skyline.jpg tower edge, foliage.jpg,
   facade.jpg). The same kernels ship inside make_clips.py, so the
   on-screen numbers are recomputed at render time from the same
   pixels.

## Claims, in narration order

**Beat 1 — Rebuilding the Picture**
- M1. Reconstruction is a weighted sum of nearby samples, weights
  falling with distance; the weight curve is the filter. — Paper §1–2
  framework (reconstruction as convolution with the kernel). ✓
- M2. Bilinear's kernel is the tent: piecewise linear, zero one
  sample away. — Standard; consistent with the paper's family
  framework and with the section's own Bilinear episode. ✓
- M3. "In nineteen eighty-eight, Don Mitchell and Arun Netravali
  asked what the best such curve could be if it were allowed to be a
  cubic." — Paper, authors, year, venue as above. ✓

**Beat 2 — Two Knobs**
- M4. The family: symmetric piecewise cubics, value and first
  derivative continuous everywhere ("smooth — value and slope
  unbroken"), zero beyond two samples, and exact on constant signals
  (partition of unity — "rebuilds a flat field flat"). — Paper §4:
  the constraints are stated there in exactly these terms, and they
  reduce the eight coefficients to the two free parameters B and C.
  Partition of unity verified numerically for six (B,C) settings:
  max error 5.2e-15. ✓
- M5. Support two samples → a four-by-four neighborhood per output
  pixel in 2D (16 samples, vs bilinear's 4). — Arithmetic from the
  support. ✓
- M6. (B,C) = (1,0) is the cubic B-spline; positive everywhere. —
  Paper §4 names it; measured kernel minimum 0.0000 (never
  negative); k(0.5) = 0.47917 = 23/48, the textbook B-spline value. ✓
- M7. (B,C) = (0, 0.5) is the Catmull-Rom spline; it passes through
  every sample (interpolating) and dips below zero on each side. —
  Paper §4 (the (0,C) cardinal cubics; (0,0.5) Catmull-Rom).
  Interpolating follows from k(1) = B/6 = 0 at B = 0 (formula;
  measured k(1) = 0.0000, k(0) = 1.0000); measured kernel minimum
  −0.0741. ✓
- M8. (1/3, 1/3) is the Mitchell filter, the paper's recommended
  setting. — Paper §5: "The (1/3, 1/3) filter … excellent image
  quality," the authors' recommendation. ✓

**Beat 3 — Blur or Ring**
- M9. "On the ivy wall, [the B-spline] keeps barely a fifth of the
  detail the other filters keep." — MEASURED: factor-3 separable
  downscale of the episode's foliage plate; retained high-frequency
  (Laplacian) energy vs the area-average reference: B-spline 19.7%,
  bilinear 53.6%, Mitchell 51.3%, Catmull-Rom 79.6%. "Barely a
  fifth" = 19.7% of the reference energy. The on-screen chip shows
  the measured percentages with the method named. ✓
- M10. The subjective test: nine expert observers, 500+ samples,
  reconstructions classified against four typifying behaviors
  (ringing, blurring, anisotropy, satisfactory); the (B,C) plane
  sorts into blur and ringing regions. — Paper §5. ✓
- M11. The line B + 2C = 1 gives quadratic convergence of fit;
  contains both the B-spline and the Catmull-Rom spline; the
  recommended trade-off region runs along it (B from 5/3 to 0).
  — Paper §5, verbatim substance. Narration says only "the line
  where the fit converges quadratically" and that both famous
  filters sit on it. ✓
- M12. "The lobes are half as deep as Catmull-Rom's" (at (1/3,1/3)).
  — MEASURED from the formula: kernel minima −0.0363 (Mitchell) vs
  −0.0741 (Catmull-Rom) = 49%. ✓
- M13. "The edge stays as tight as bilinear's — and on this rooftop
  edge, nothing rings at all." — MEASURED on the skyline plate's
  water-tower edge (scanline y=767, 6× reconstruction, overshoot/
  undershoot referenced to the source samples' own local extrema):
  Mitchell overshoot 0.00%, undershoot 0.00%, 10–90 width 1.83
  samples = the tent's 1.83; B-spline width 2.83; Catmull-Rom
  undershoot 3.1%, width 1.50. (The episode's make_clips.py
  recomputes these from the same 2D reconstruction it displays;
  an independent lab run of the same method read Catmull-Rom's
  dip as 2.7% off a plain-luminance profile — the shipped code's
  RGB-mean profile gives 3.1%. The narration quotes no number
  for Catmull-Rom, only the dip's existence.) The claim is explicitly scoped to
  "this rooftop edge" because it is an edge measurement, not a
  theorem. ✓

**Beat 4 — Where It Lives**
- M14. pbrt's MitchellFilter defaults to B = C = 1/3. — pbrt source:
  `FindOneFloat("B", 1.f/3.f)`, `FindOneFloat("C", 1.f/3.f)`; book
  §7.8 gives the family and the B + 2C = 1 recommendation. ✓
- M15. ffmpeg's "bicubic" scaler is this family ("2-tap cubic
  BC-spline (AKA Mitchell-Netravali spline)"), B and C set by its
  two parameters (defaults 0.0 and 0.6). — ffmpeg scaler docs.
  Narration claims only the family identity and that the parameters
  are B and C; the differing defaults are not narrated. ✓
- M16. ImageMagick reaches for Mitchell by default when enlarging
  (no filter chosen). — ImageMagick docs: "the filter defaults to
  Mitchell for a colormapped image, an image with a matte channel,
  or if the image is enlarged." Narration scopes the claim to
  enlarging. ✓
- M17. The texture path still runs the five hardware filters of the
  section's earlier episodes; Mitchell/Lanczos are not texture-unit
  sampler settings. — Framing established by the section itself
  (Point Sampling → Anisotropic cover the sampler settings of the
  graphics APIs); the cost half of the sentence is M5's arithmetic. ✓

## Corrections and exclusions made during drafting

- DROPPED: "a third of the way along the line" for (1/3,1/3). On
  the segment from (1,0) to (0,0.5), B = 1/3 is two-thirds of the
  parameter range; what is true is that the two knobs sit EQUAL
  there. Narration says exactly that.
- NOT USED: the popular simplification "B is the blur knob, C is
  the ringing knob." The paper does not say it; the narration uses
  the paper's behavior map instead (along the recommended line,
  one end blurs, the other rings).
- NOT NARRATED: the notch filter (3/2, −1/4) — the paper's second
  find, with frequency response zero at Nyquist and strong
  postaliasing suppression. Measured here: its kernel never goes
  negative (min 0.0000). Its antialiasing story belongs to the
  Anti-Aliasing section; including it would also have broken the
  episode's length budget. Recorded here so the omission is a
  decision, not an oversight.
- NOT NARRATED: ffmpeg's differing bicubic defaults (B=0, C=0.6)
  and ImageMagick's internal filter:b/filter:c defaults — tool
  trivia that would date the episode; the family identity is the
  durable claim.
- Cross-reference check: the beat-4 close ("That is the next
  episode") names Lanczos Resampling, Ep103, which directly
  follows. No numbered episode citations are spoken anywhere in
  the script.

## Neighbour flag (for the parent, not this episode's problem)

Anisotropic Filtering's beat-4 close presents its five filters as
"the set" and ends "sampling a texture is only half the aliasing
story." With Mitchell and Lanczos now following it, that closing
handoff lands two episodes early, and its "sampler setting"
framing needs the caveat this episode's beat 1 supplies (the five
are the texture-unit settings; reconstruction off that path is a
second life for the same question). Not re-recorded — outside
this commission; flagged for the insert pass's xref audit.

Result: 17 claims checked, 0 shipped uncorrected (2 drafting
errors caught and fixed above, before recording).
