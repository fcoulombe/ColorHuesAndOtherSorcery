# Episode 12 — What is Y′CbCr matrix? — manifest

## FOLD + GREY FIX — Dec 4, 2026 (owner decisions, later pass)
Beat 1 gained a NEW opening passage (~30 s): the weighted-sum "why"
that used to be Episode 11's standalone beat — why the Y-row
weights are 0.299 / 0.587 / 0.114 (they follow the eye's
sensitivity; green dominates because human vision is most sensitive
to green; blue barely registers). The whole extended beat 1 was
re-recorded as ONE Rueful Umbrella take so the performance is
continuous (169 words; the pre-fold take is preserved as
audio-umbrella/beat1-pre-fold.bak.mp3). The passage also gives the
old text's "The first row is those luma weights" its antecedent.
Animation: new `_b3_open` page in make_clips.py — the Y row builds
term by term (contributions grow under each channel bar, then slide
into the Y′ bar totalling 0.555, blue receding at "barely
registers"), crossfading into the existing matrix page, whose
internal timings are unchanged (pure offset; passage end measured
by silence detection at segment 30.24 s). Beat 1 subtitles
regenerated in all 7 languages (EN 52 cues total). Beats 2–4
unchanged; nothing renumbered.
Y-GREY FIX (owner, same pass): in the plane-layout beat (beat 4),
the Y′ cells of the packed row and the Y′ plane row were tinted by
each pixel's actual luma. They are now ONE uniform grey,
Y_GREY = (168, 168, 168) — the median of the old values — in
make_clips.py `b6`; the source-photo strip and the uniform Cb/Cr
cells are untouched. Clips re-rendered explicitly; frame from the
final verified uniform (samples 163–170, x264 noise around 168).
Continuity flag (noted, not rewritten): beat 3 opens "Here is
where the real saving happens: chroma subsampling" — a standing
tension with Episode 11's new remap beat, whose 24 → ~12 tally is
largely realised by that subsampling.
VM build verification (Dec 4, 2026): plains 199.20 s (segments
69.13 / 35.34 / 57.01 / 37.77), with-intro-outro finals 216.23 s,
7 subtitle tracks per final. Frame grabs verified: intro card
"What is Y′CbCr matrix?" (prime, hue 72.6°), the opening page
(portrait, mid-build and summed), plane layout with uniform greys.
The Mac deliverable is the owner's rebuild from the synced inputs
(clean step required — beat 1's segment changed; the re-rendered
clips are synced, so no Mac-side clip render is needed).

Split part 2 of the former combined "What is Y'CbCr / YUV?" episode
(owner decision, Dec 4, 2026): the conversion matrix and all the
variations. The model and its origins are Episode 11, "What is
Y′CbCr?" (ep11-ycbcr); the texture episode follows as Episode 13.
This folder was built from ep11-ycbcr's tooling; the four beats are
the combined episode's beats 3–6 with their takes, clips and timings
intact, renumbered 1–4. SOURCE-QUALITY note (carried from the
combined episode): the manuscript tab holds only author instruction
notes for the conversion and range beats, so those two beats are
grounded in the tab's linked Wikipedia articles (YCbCr and its
Conversions section); subsampling and plane layout paraphrase the
tab itself.

## Beats
1. **Conversion sRGB to Y'CbCr** — combined beat 3, extended by the
   Dec 4, 2026 fold (see top section) (69.13 s).
2. **Range — full vs TV** — combined beat 4 (35.34 s).
3. **Chroma subsampling** — combined beat 5, including the Dec 4,
   2026 chroma-sample-offset passage (57.01 s).
4. **Plane layout** — combined beat 6, with the Dec 4, 2026 uniform
   Y-grey fix (37.77 s).

## Build (VM, Dec 4, 2026; superseded numbers in the top section)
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
  Y′CbCr matrix?", hue 72.6°; settled card frame-checked in the final.
- The Mac deliverable is the owner's rebuild from the synced inputs
  (build_all.py ep12-ycbcr-matrix).
