# Episode 12 — What is YCbCr matrix? — manifest

Split part 2 of the former combined "What is Y'CbCr / YUV?" episode
(owner decision, Dec 4, 2026): the conversion matrix and all the
variations. The model and its origins are Episode 11, "What is
YCbCr?" (ep11-ycbcr); the texture episode follows as Episode 13.
This folder was built from ep11-ycbcr's tooling; the four beats are
the combined episode's beats 3–6 with their takes, clips and timings
intact, renumbered 1–4. SOURCE-QUALITY note (carried from the
combined episode): the manuscript tab holds only author instruction
notes for the conversion and range beats, so those two beats are
grounded in the tab's linked Wikipedia articles (YCbCr and its
Conversions section); subsampling and plane layout paraphrase the
tab itself.

## Beats
1. **Conversion sRGB to Y'CbCr** — combined beat 3 (39.91 s).
2. **Range — full vs TV** — combined beat 4 (35.34 s).
3. **Chroma subsampling** — combined beat 5, including the Dec 4,
   2026 chroma-sample-offset passage (57.01 s).
4. **Plane layout** — combined beat 6 (37.77 s).

## Build (VM, Dec 4, 2026)
- Plains 170.04 s (both orientations); with-intro-outro finals
  187.03 s; 7 subtitle tracks embedded per final.
- Loudness −15.96 LUFS (landscape plain, loudnorm measure).
- Joins: narration content verified continuous against the decoded
  segments (RMS-envelope correlation 0.905 at the beat-3 boundary;
  per-join local alignment corr 0.86 / 0.96 / 1.00). The room-tone
  bed dips present at joins 1 and 3 (~60 ms / ~34 ms, ~70 ms before
  the boundary) are a pre-existing characteristic of these segments:
  the pre-split combined episode's finals show the same dips at the
  same joins (66 ms / 25 ms). No content loss, no new gaps.
- Intro/outro cards generated new for this episode: title "What is
  YCbCr matrix?", hue 72.6°; settled card frame-checked in the final.
- The Mac deliverable is the owner's rebuild from the synced inputs
  (build_all.py ep12-ycbcr-matrix).
