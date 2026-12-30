# What is ICtCp? — manifest

Episode 126 of Color, Hues, And Other Sorcery (Color Spaces and Models
atlas, Ep120–133; position 7 of the section). Produced Dec 30, 2026 in
the Dec 29–30 pipeline pattern (CIELAB pilot machinery), under the
owner's full-production commission.

## Narration
- 515 words (whitespace count of panels.NARR), 4 beats, sentence
  counts [6, 6, 5, 6] in English and in every one of the 8 subtitle
  languages (make_subtitles asserts per-beat equality).
- Rueful Umbrella takes in audio-umbrella/: raw 47.28 / 53.32 /
  49.48 / 45.80 s, all > 10 KB. Fitted segment durations (atempo 0.92 +
  TAIL_PAD {2: 0.16, 3: 0.49}, pads computed from ASR-measured tails
  1.369 / 0.587 / 0.261 s by pad = clamp(0.75 − tail, 0, 0.6) — beat 1's
  tail already exceeded 0.75 s so it takes no pad; last beat unpadded):
  51.39 / 58.12 / 54.27 / 49.78 s; plain total 213.56 s.
- timings.json: faster-whisper (Mac, chaos-whisper-venv), sentence
  counts [6, 6, 5, 6] matching the script; every sentence's
  word_starts count equals its DISPLAY word count. word_start indices
  used by make_clips.py verified against timings.json + DISPLAY:
  (beat 2, sent 1, word 6) = "four", (beat 2, sent 2, word 8) = "HLG",
  (beat 3, sent 4, words 9 / 10 / 12) = "4:4:4," / "4:2:2" / "4:2:0",
  (beat 4, sent 4, word 10) = "Dolby". make_timings.py carries
  episode-specific spoken expansions for the DISPLAY tokens BT.2100
  ("twenty-one hundred"), BT.2124 ("twenty-one twenty-four") and 2016
  ("twenty sixteen"), without which the ASR alignment mis-expands or
  crashes on those tokens.

## Durations (verified by ffprobe on the VM copies)
- Plain landscape: 213.57 s (with-intro 223.57 s minus the 10 s card).
- With-intro-outro landscape final: 230.60 s (≤ 300 s gate ✓), video /
  audio agreement OK in join_umbrella, 8 mov_text subtitle tracks.
- With-intro-outro portrait final: 230.63 s, exists, also 8 tracks.
- Chapters in chapters.md (intro 0:00, beats at 0:10 / 1:01 / 1:59 /
  2:53).

## Cards
- Intro card title read from the rendered frame: "What is ICtCp?" —
  correct, Title Case, no episode number.
- Outro cards: make_outro_cards.py log printed hue 4.9 (section
  anchor 259.9 + 6 × 137.508 golden-angle walk, position 7) ✓.
- HEADERS == panels.TITLES (build_umbrella sets HEADERS =
  panels.TITLES; header pill frames read: "When HDR Broke YCbCr",
  "Cones First, Then the Curve", "Intensity That Stays Put").

## Claims audit
All narration claims audited against the verified fact spine before
recording; anchors in source.md. Spine items carried: ICtCp/ICTCP/ITP
naming; Dolby Laboratories origin from Ebner & Fairchild's IPT
(1998); specified in ITU-R BT.2100 (2016); I = intensity, CT = tritan
(blue–yellow), CP = protan (red–green); pipeline BT.2020 linear RGB →
LMS matrix (deliberate ~4% crosstalk, hedged on screen and in
narration to hue-line straightness) → PQ (SMPTE ST 2084) or HLG on
each LMS channel → opponent matrix, with I = 0.5L′ + 0.5M′ exact;
ranges I 0–1, CT/CP −0.5…+0.5; 4:4:4 / 4:2:2 / 4:2:0 support;
near-constant luminance vs YCbCr's gamma-domain luma (hedged
"nearly" / "barely"); ΔEITP per BT.2124 (CT × 0.5, Euclidean, × 720,
≈1 ≈ one JND, hedged "about"); ICtCp lives in pipelines/measurement,
did NOT replace YCbCr in broadcast; Dolby Vision Profile 5's IPTPQc2
named as a relative. Cross-references: previous Natural Color System
(Ep125, not named in narration), next IPT (Ep127, the closing
hand-off line); no episode above 133 referenced by number; the
series' own CICP episode is not referenced anywhere. American
"color" throughout; no planning language on screen. Every on-screen
number is computed in make_clips.py from the real BT.2100 matrices:
the same-luma pair (272 vs 583 nits, ×2.1), the constant-I vs
constant-Y′ sweeps (luminance spread ×1.21 vs ×3.62), the 4:2:0
subsampling comparison (mean brightness error ×7.4 lower for ICtCp
on the synthetic scene), the sample pixel's LMS / LMS′ / ICtCp
readouts, and the ΔEITP 1 / 5 / 15 pairs.

## Visual verification (frames read from the final)
Intro card (title correct), beat 1 header pill at beat start with
the headline still gated (HDR_CLEAR = 3.0) and present at +4.5 s,
beat 1 Y′/Cb/Cr split panels, beat 1 same-luma pair, beat 2 header
gate + pixel→LMS values, beat 2 PQ curve with staggered point
labels, beat 3 constant-I/Y′ sweep rows, beat 3 subsampling panels,
beat 2→3 join frame (header fading in, headline gated), beat 4
broadcast panel, outro card. Four defects found in pre-build frame
tests and fixed before the Mac build: Cb/Cr panel labels overlapping
each other in beat 1; beat 1's luminance bars colliding with the
×2.1 line and the bottom band (relaid out as numbers); PQ-curve
point labels colliding with each other and the "Applied to…" panel
line overflowing its panel (labels staggered/shortened, panel
widened); the crosstalk chip's sub-line overflowing its chip
(shortened). All fixed frames re-read clean, and the corresponding
final frames were re-read after the build.

## Flags
1. The SSH/scp proxy was intermittently dropping transfers
   (BlockingIOError in ssh-connect-proxy.py); all transfers were
   completed via 900 KB tarball parts with retries and md5-verified
   on both directions (outbound folder md5 019bc193…, inbound finals
   tarball md5 45035ee8…). No corrupt or partial file was used.
2. The VM's /tmp tmpfs was 100% full during authoring (a foreign
   451 MB tool-output file); an early scratch copy of make_clips.py's
   header was truncated by it. The scratch was regenerated, verified
   complete (all utility functions present, syntax-checked), and the
   finished make_clips.py was md5-matched between VM and Mac before
   the build. No episode file was affected.
3. The Mac build ran under the shared build lock in the standard
   pattern (make_clips.py explicitly, then build_all.py ictcp);
   SUMMARY OK in 72 s of build_all time.
4. On-screen tagline in the beat 4 hand-off panel, "Television,
   wide gamut, ten thousand nits", refers to PQ's 10,000 cd/m² peak
   (ST 2084); it is a panel tagline, not a narration claim.
5. Nothing was uploaded anywhere; staging package only.
