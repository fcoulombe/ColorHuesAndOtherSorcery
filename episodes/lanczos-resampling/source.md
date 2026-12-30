# What is Lanczos Resampling? — sources (Ep103)

Primary sources, consulted in full for the claim audit
(files/doc-review/ep103-lanczos-claim-audit-2026-12-26.md):

- Ken Turkowski, "Filters for Common Resampling Tasks," in
  Graphics Gems I (Academic Press, 1990), pp. 147–165. Author's
  preprint (dated 10 April 1990) read in full:
  people.csail.mit.edu/ericchan/bib/pdf/ResamplingFilters.pdf —
  the Lanczos2/Lanczos3 kernel formulas (sinc windowed by a
  stretched sinc, his eq. for the windowed sinc), the two-/three-
  lobed naming, the sampled frequency-response comparison the
  narration paraphrases (his caveat: sampled filters), the
  decimation tables the footprint math follows, and footnote 1's
  report of Turkowski & Gabriel's 1979 Ampex experiments
  ("the best compromise in terms of reduction of aliasing,
  sharpness, and minimal ringing").
- FFmpeg scaler documentation (ffmpeg.org/ffmpeg-scaler.html):
  lanczos = "sinc windowed sinc"; the width (taps) is set by
  param0 and defaults to 3.
- ImageMagick filter documentation
  (usage.imagemagick.org/filter/#lanczos): Lanczos is the default
  filter when no filter choice is made and the image is shrunk.
- mpv manual (mpv.io/manual): `lanczos` among the GPU scalers,
  `ewa_lanczos` the elliptical variant; `mitchell` is listed with
  scale-param1/scale-param2 — the texture-path counterpart claim
  in the narration ("the texture unit still cannot afford it")
  is the episode's framing of the GPU texture-unit sampler menus
  shown on screen, which offer no Lanczos.
- AMD FidelityFX Super Resolution 1.0: Lottes, "FidelityFX Super
  Resolution" (SIGGRAPH 2021 course slides) and ffx_fsr1.h —
  EASU is "a locally adaptive elliptical Lanczos-like filter";
  the kernel began as a polynomial approximation to lanczos(2);
  fixed 12-tap window; output clamped to the local 2×2 texel
  min/max against ringing (the clamp beat 4 demonstrates).

Background only (not narrated beyond the naming line): the window
is Cornelius Lanczos's sigma factor (Lanczos, 1956), applied to
truncated Fourier series by Duchon (1979).

Measured in the kernel lab (Dec 26, 2026) and recomputed inside
make_clips.py at build time: the kernels are zero at every
nonzero integer (interpolating); kernel minima a=2 −0.086,
a=3 −0.147; on the episode's rooftop edge the a=3 reconstruction
undershoots the darkest local source sample by 3.8% of the edge
range (2D method — the value the narration and chips quote);
on the ivy plate shrunk 3×, detail kept is 80% (a=2) and 102%
(a=3) against the area-average reference.
