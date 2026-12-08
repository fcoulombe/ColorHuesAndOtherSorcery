# Episode 12 — What is Y′CbCr Matrix? — manifest

## PUBLISHED — Dec 5, 2026
Episode 12 is LIVE on YouTube: https://youtu.be/kPvasgKA9FY
(published Dec 5, 2026 ~19:06 EST, Public). Playlist
PLWO5bX6m1JgA verified at publish: exactly 12 videos,
Ep1 → Ep12, Ep12 last. Ep11 (ALm9-5PiEWI) gained its
"▶ Next episode: What is Y′CbCr Matrix?" description line,
and its end screen now points to Ep12. Feed launch stays
Wed Jan 6, 2027.
Final package: FIVE beats (segments 47.10 / 69.13 / 35.34 /
57.01 / 37.77; finals 263.33 s in both orientations, 4:23),
chapters 0:00 Intro / 0:10 The conversion is a matrix /
0:57 Conversion sRGB to Y'CbCr / 2:06 Range — full vs TV /
2:42 Chroma subsampling / 3:39 Plane layout; 7 subtitle
tracks published (EN + fr/es/it/pa/pt/zh; Portuguese a
SINGLE unsplit track; no Hindi track — the owner's call,
still open); no studio dubs recorded.
Production history of the published cut: split part 2
(Dec 4, 2026) with the weighted-sum fold and the uniform
Y-grey fix; the Rec.2020 label fix (Dec 5, 2026, next
section); a NEW intro beat (Dec 5, 2026) presenting the
conversion and the matrix in general form before the
details; and the symbolic K-form matrix + inverse cameo
(Dec 5, 2026, from the owner's Wikipedia screenshots —
the grid assembles in K coefficients under "KR + KG + KB
= 1 · set by the primaries", flips to the BT.601 numbers,
and the inverse matrix closes the beat). Staging history:
the first staging (J3n_4xp8Ymg, the pre-intro 216.23 s
cut) was deleted once the final staging verified; the
published video is the second staging, kPvasgKA9FY. The
upload copy is the owner's Mac rebuild (clean + build,
Dec 5, 2026) of the final sources.
Beat list with the intro beat (the Beats section below
predates it): 1. The conversion is a matrix (47.10 s,
NEW) · 2. Conversion sRGB to Y'CbCr (69.13 s) · 3. Range
— full vs TV (35.34 s) · 4. Chroma subsampling (57.01 s)
· 5. Plane layout (37.77 s).

## REC.2020 LABEL FIX — Dec 5, 2026 (owner-approved)
Under the owner's Dec 5, 2026 standing rule (standard names on
screen when mentioned), a names audit of the Dec 4 finals found
13 of 14 standard mentions covered; the one gap was beat 1's
derivation page. The narration speaks "six oh one" (deriv
≈31.3 s), "seven oh nine" (≈32.6 s), "twenty twenty"
(≈34.3–35.1 s; final-cut 74.5–75.4 s), but the 2020 ghost
triangle was keyed to stale sub-timing estimates: it only began
fading at deriv 35.4 s — after the mention had ended — was
capped at 0.6 × a dim grey (70,70,76), and its label sat on the
dark page just above the locus fill, where dark ghost ink cannot
read at any alpha. Fix in make_clips.py `_b3_deriv`: the ghost
loop is parameterised per standard; 601 is untouched (t0 32.7,
cap 0.6, ink (70,70,76)); for 2020 the fade starts at deriv
33.9 s (rising as "twenty" begins, full by the second "twenty"),
alpha cap 1.0 with darker ink (40,40,46), and the label offset
moved (12,−6) → (−12,16) so "2020" sits beside the G vertex on
the bright locus fill, mirroring the 601 label's placement. The
stale docstring timings were corrected to the SRT-derived
values. No chip was needed — the episode's own ghost-label
design now lands on its mention.
CAPTION FLAG — NOT A DEFECT (same audit): the caption "Rec. 709
primaries" at final-cut 73.5–76 s was flagged as possibly one
step ahead of the morph. Frame evidence shows the plotted
points are Rec.709's own — G (0.30, 0.60), R (0.64, 0.33),
B (0.15, 0.06), D65 — with the bright white 709 triangle drawn
at deriv 32.3–33.3 s, as "seven oh nine" is spoken; what read
as "the 601 triangle" is the deliberately ghosted 601
comparison triangle behind it (shares its R and B vertices with
709; G differs by 0.01 in x, ~5 px). Caption and triangle agree;
no caption change was made.
Beat-1 clips re-rendered at 30 fps (both orientations, 69.13 s
each); VM clean rebuild verified: finals 216.23 s landscape and
portrait, 7 subtitle streams each; frames at 74.0 / 74.6 /
75.2 s (landscape) and 74.6 s (portrait) show the 2020 label
legible mid-mention. Changed source + both clips synced to the
Mac byte-verified; the owner's Mac rebuild (clean + build,
Dec 5, 2026) produced the current finals, and the 74.6 s frame
of the Mac landscape final confirms the "2020" label legible in
dark ink on the green locus fill. YouTube package prepared
Dec 5, 2026 (publishing checklist instance, both assets, 7
Studio subtitle tracks); feed launch Wed Jan 6, 2027.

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


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 22 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Count includes the portrait split-label completion “left edge,” → “Left edge,” (the landscape form was on the audit list). Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
