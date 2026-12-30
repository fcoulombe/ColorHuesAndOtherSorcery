# Sources — What is Mitchell Filtering? (Ep102)

Primary, in the order the narration leans on them:

1. **Mitchell, D. P. & Netravali, A. N. — "Reconstruction Filters
   in Computer Graphics."** SIGGRAPH 1988, Computer Graphics 22(4),
   pp. 221–228. The two-parameter B/C family of piecewise cubics:
   the continuity + partition-of-unity constraints, the named
   members (cubic B-spline (1,0), Catmull-Rom (0, 0.5), Duff's
   tensioned B-splines (B,0)), the nine-observer subjective test,
   the line B + 2C = 1 and quadratic convergence, the recommended
   (1/3, 1/3) filter, and the notch filter (3/2, −1/4). PDF:
   cs.utexas.edu mirror of the paper.
2. **Pharr, Jakob & Humphreys — Physically Based Rendering, 3rd
   ed.**, §7.8 "Image Reconstruction" + pbrt source
   (src/filters/mitchell.cpp): MitchellFilter parameter defaults
   B = 1/3, C = 1/3; the filter is separable.
3. **ffmpeg libswscale documentation** (ffmpeg.org/ffmpeg-scaler.html):
   "bicubic: 2-tap cubic BC-spline (AKA Mitchell-Netravali
   spline). The B and C parameters can be configured by setting
   param0 and param1, defaulting to 0.0 and 0.6 respectively."
4. **ImageMagick command-line options** (-filter): "If you do not
   select a filter with this option, the filter defaults to
   Mitchell for a colormapped image, an image with a matte
   channel, or if the image is enlarged. Otherwise the filter
   defaults to Lanczos." Plus the filter:b / filter:c expert
   defines ("defined by a research paper by Mitchell-Netravali").

Measured on this episode's own plates (Dec 26, 2026; method in
the claim audit): partition of unity exact to 5.2e-15 across the
family; kernel minima B-spline 0.0000, Mitchell −0.0363,
Catmull-Rom −0.0741; rooftop-edge response at 6× (overshoot /
undershoot / 10–90 width): tent 0 / 0 / 1.83, B-spline 0 / 0 /
2.83, Mitchell 0 / 0 / 1.83, Catmull-Rom 0 / 3.1% / 1.50;
ivy-wall detail retained at ÷3: B-spline 19.9%, bilinear 53.7%,
Mitchell 51.5%, Catmull-Rom 79.8% of the area-average reference's
high-frequency energy.
