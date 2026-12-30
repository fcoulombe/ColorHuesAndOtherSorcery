# What is Lanczos Resampling? — Ep103 (Filtering)

Full production, Dec 26, 2026 (owner commission, Color chat,
Dec 26, 2026: "Add both after Anisotropic and produce them in
full" — this episode and Ep102 Mitchell Filtering inserted at
the end of Filtering). Lanczos closes the Filtering section.
This stub supersedes the insert-pass records stub of the same
day.

Beats: 1 The Perfect Curve · 2 Cut Down to Size · 3 The Ringing
Tax · 4 Where It Lives. Narration 546 words (Rueful Umbrella,
whole-beat takes, in audio-umbrella/). Claim audit:
files/doc-review/ep103-lanczos-claim-audit-2026-12-26.md —
17 claims checked against primary sources (Turkowski, Graphics
Gems 1990, read in full; FFmpeg scaler docs; ImageMagick filter
docs; mpv manual; AMD FSR 1.0 sources), 0 shipped uncorrected;
1 drafting overreach dropped pre-recording (an "mpv default"
phrasing — version-dependent). One measured value was aligned
after the shipped code recomputed it: the a=3 rooftop undershoot
is 3.8% (lab read 3.5%), and beat 3 was re-recorded with the
corrected line before the build.

All visuals computed from the true Lanczos kernel (sinc x
stretched sinc) on the episode's photographic plates (shared
with Ep102: facade, skyline, foliage): the sinc-sum scanline
strip, the sinc x window = product build, the a=2/a=3 morphs,
the measured detail-kept split (80% / 103%), the rooftop
profile with its 3.8% undershoot and clamp, the 16 -> 144
downscale footprint, the kernels' true frequency responses
against the ideal rectangle, the FSR-style local clamp demo,
and a filterless (aliased) shrink closing into Ep104 Aliasing.

Build route: MAC (owner's Dec 26 direction). VM side is
authoring + proof frames only; see manifest.md for the Mac
manifest, verification table and the combined build command.
Expected finals ~256 s each orientation, 8 subtitle streams
(en + fr/es/it/pt-br/pt-pt/zh/pa; pt-BR and pt-PT genuinely
distinct). Segment durations 49.81 / 58.54 / 67.61 / 60.52 s.
