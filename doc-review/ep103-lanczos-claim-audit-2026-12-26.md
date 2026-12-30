# Claim audit — Ep103 "What is Lanczos Resampling?" (lanczos-resampling)

Written Dec 26, 2026, BEFORE recording, per the series rule: every
claim in the narration checked against a primary source, or measured
from the episode's own pixels with the method stated. The insert
pass (Mitchell + Lanczos after Anisotropic Filtering) was
commissioned by the owner the same day.

## Primary sources

1. **Turkowski, "Filters for Common Resampling Tasks," Graphics
   Gems I (Academic Press, 1990), pp. 147–165** — author preprint
   dated 10 April 1990 (Apple Computer), read for this audit. The
   Lanczos kernel definitions, the frequency-response comparisons,
   the decimation tables and the 1979 Ampex footnote are all his.
2. **ffmpeg libswscale documentation** (ffmpeg.org/ffmpeg-scaler.html)
   — the `lanczos` entry.
3. **ImageMagick command-line options documentation** (-filter page)
   — the default-filter rule.
4. **mpv manual** — the GPU scaler list (`lanczos`, `ewa_lanczos`).
5. **AMD FSR 1.0**: Timothy Lottes, SIGGRAPH 2021 Advances in
   Real-Time Rendering course slides, and the FSR source header
   (ffx_fsr1.h) describing EASU.
6. Episode measurements: `/tmp/kernel_lab*.py` runs of Dec 26, 2026 —
   the true Lanczos formula applied to this episode's own plates
   (skyline.jpg tower edge, foliage.jpg, facade.jpg). The same
   kernels ship inside make_clips.py, so on-screen numbers are
   recomputed at render time from the same pixels.

## Claims, in narration order

**Beat 1 — The Perfect Curve**
- L1. The sinc is the ideal reconstruction filter: a signal sampled
  above twice its highest frequency is rebuilt exactly by sinc
  interpolation. — Turkowski §1 (sinc as the ideal low-pass, citing
  Oppenheim & Schafer); the band-limit framing matches the
  section's own Point Sampling episode. Narration: "If the samples
  kept everything slower than half the sampling rate, one curve
  rebuilds the signal exactly." ✓
- L2. The sinc never ends; its lobes decay slowly, so exact use
  would need every sample for every output. — Turkowski: "the sinc
  function never goes to zero, but approaches it slowly, [so] we
  multiply it by an appropriate windowing function." ✓

**Beat 2 — Cut Down to Size**
- L3. The Lanczos kernel is sinc(x)·sinc(x/a) inside |x| < a, zero
  outside. — Turkowski's definitions of Lanczos2 and Lanczos3,
  verbatim form. ✓
- L4. Lobe structure: a = 2 keeps the central lobe and one negative
  lobe per side (4 samples wide, 16 samples per output pixel in
  2D); a = 3 keeps one more, positive, per side (6 wide, 36). —
  From the formula (2a − 1 lobes total); Turkowski's own naming is
  "two-lobed" / "3-lobed." Support arithmetic: (2a)² taps. ✓
- L5. Interpolating: the kernel is 1 at zero and 0 at every other
  whole sample, so an output landing on an input copies it. —
  Turkowski's zero-phase note ("contributions from other than the
  central pixel are zero"); verified numerically: max |L| at
  nonzero integers ≤ 3.2e-17 for a = 2 and a = 3. ✓
- L6. "Named for Cornelius Lanczos, whose window this is." — The
  stretched-sinc window is Lanczos's sigma factor (Lanczos,
  Applied Analysis, 1956), applied to resampling by Duchon (1979);
  Turkowski names the family "Lanczos-windowed sinc functions."
  The narration claims nothing beyond the naming and the window's
  identity. ✓ (The Duchon attribution is background only and is
  not narrated.)

**Beat 3 — The Ringing Tax**
- L7. "Shrunk to a third, the ivy wall keeps four fifths of its
  fine detail under the two-lobe filter, and all of it — and then
  some — under three." — MEASURED: factor-3 separable downscale of
  the episode's foliage plate, retained high-frequency (Laplacian)
  energy vs the area-average reference: Lanczos a=2 80.1%, a=3
  102.4%. "And then some" is the measured overshoot of the
  reference's energy — the a=3 filter puts back slightly more
  high-frequency energy than the reference contains (its negative
  lobes at work). The chip shows both measured numbers with the
  method named. ✓
- L8. "On the rooftop edge, the three-lobe filter dips three and a
  half percent under the darkest sample it read." — MEASURED on
  the skyline plate's water-tower edge (scanline y=767, 6×
  reconstruction, referenced to the source samples' own local
  extrema): a=3 undershoot 3.50%, overshoot 1.76%; a=2 undershoot
  3.36%; the tent filter 0.00% both ways (a positive kernel cannot
  leave the samples' range). Scoped to "the rooftop edge" in the
  narration because it is a measurement, not a theorem. ✓
- L9. Downscaling stretches the kernel by the reduction factor;
  the two-lobe footprint grows from 16 to 144 samples at factor 3.
  — Turkowski's decimation tables are built exactly this way (his
  decimate-by-2 Lanczos2 spans ±4 source samples); (2a·s)² taps at
  factor s. ✓
- L10. Turkowski's comparisons: the Lanczos filters kept more of
  the passband than the others except the box, and cut more of
  the stopband than the others except a Gaussian; Lanczos3 came
  closest to the ideal filter shape of all filters evaluated. —
  His frequency-response section, near-verbatim, including his
  hedges ("except maybe…") which the narration keeps as
  "everything but the box filter … everything but one Gaussian."
  His own caveat stands in his text: the comparison is of the
  SAMPLED filters, whose labels are "actually misnomers" — the
  narration attributes the finding to "Turkowski's tables," which
  is where it lives. ✓

**Beat 4 — Where It Lives**
- L11. The 1979 Ampex experiments (Turkowski & Gabriel): among
  box, Gaussian, truncated sinc and windowed sincs, "the
  Lanczos-windowed sinc functions offered the best compromise in
  terms of reduction of aliasing, sharpness, and minimal
  ringing." — Turkowski, footnote 1, verbatim substance; narration
  attributes it as reported by Turkowski. ✓
- L12. ImageMagick's default filter when shrinking (no filter
  chosen) is Lanczos. — ImageMagick docs: "If you do not select a
  filter … the filter defaults to Mitchell [for colormapped /
  matte / enlarged]. Otherwise the filter defaults to Lanczos." ✓
- L13. ffmpeg's scaler offers `lanczos` — "sinc windowed sinc" —
  with the width set by a parameter defaulting to 3. — ffmpeg
  scaler docs, verbatim substance. ✓
- L14. mpv's GPU scaler offers Lanczos (and its EWA variants).
  — mpv manual scaler list. Narration: "the video player mpv
  scales with it." No default-scaler claim is made (defaults vary
  by version and profile). ✓
- L15. FSR 1.0's EASU is a locally adaptive Lanczos-like filter
  whose kernel began as a polynomial approximation to Lanczos-2;
  it runs a fixed 12-tap window and clamps its output to the
  local 2×2 texel min/max against ringing. — Lottes's SIGGRAPH
  2021 course slides + the FSR source header. Narration claims
  the approximation origin and the clamp; the tap count is not
  narrated. ✓
- L16. The beat-1 visual's premise: rebuilding the facade from a
  quarter-size downscale, Lanczos restores detail the tent leaves
  smeared. — MEASURED roundtrip RMSE vs the original crop
  (facade, 4× down then 4× up): Lanczos a=3 11.12, a=2 11.39,
  Catmull-Rom 11.41, Mitchell 12.15, bilinear 12.37, B-spline
  13.85 (8-bit levels). Visual only; no number is narrated. ✓
- L17. The closing handoff: the next episode is Aliasing (Ep104,
  opening the Anti-Aliasing section). — sections.json order. The
  episode names no other episode numbers anywhere. ✓

## Corrections and exclusions made during drafting

- DROPPED: any "mpv's default scaler is Lanczos" phrasing —
  version/profile-dependent (true for the current default
  profile per mpvplayer.org's quality page; older manuals
  differ). The durable claim is availability, which is what the
  narration says.
- AVOIDED: "a is the number of lobes" (a common shorthand that
  miscounts: the kernel has 2a − 1 lobes in total). The narration
  counts the lobes explicitly per side.
- NOT NARRATED: the partition-of-unity contrast — Mitchell's
  family sums to exactly 1 by construction (measured ≤ 5.2e-15);
  Lanczos's shifted sums ripple (measured: a=2 up to +1.9%, a=3
  within −0.6%..0), which is why real implementations normalize
  by the weight sum (this episode's resampler does). Recorded
  here as a true, measured distinction that the narration omits
  for length.
- NOT NARRATED: Duchon 1979 as the filter's formulator — the
  naming sentence (L6) carries only what the name itself claims.

Result: 17 claims checked, 0 shipped uncorrected (1 drafting
overreach — the mpv default — caught and fixed above, before
recording).

SHIPPED-VALUE ALIGNMENT (Dec 26, 2026, after the make_clips
import check): the shipped 2D edge method in lanczos-resampling/
make_clips.py measures the a=3 undershoot at 3.79% (overshoot
1.8%), where the lab's earlier pass read 3.50%. The narration was
aligned BEFORE the final take: beat 3 now says "three point
eight percent", the chip prints the computed 3.8%, and beat 3
was re-recorded from the corrected text (whole-beat take, per
fleet rule). Detail-kept values from the shipped code: a=2
80.3%, a=3 102.8% — the narration's "four fifths" and "all of
it, and then some" stand as written.
