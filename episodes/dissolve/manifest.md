# What is Dissolve? — production manifest

Episode 134 (Blend Modes atlas, Ep134–158; position 1 of the
section). Produced Dec 30, 2026 in the blend-modes wave-1 pipeline,
mirroring the alpha-to-coverage machinery file for file. Draft and
claims audit inherited from the first (interrupted) crew and adopted
as-is after verification.

## Narration
- 461 words total (beats 114 / 117 / 111 / 119 by the prep-sheet
  count), verified BEFORE recording — inside the 450-word standard
  target band, under the 660 hard cap.
- Sentence counts [6, 6, 6, 9] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes in audio-umbrella/: 647,012 / 679,652 /
  780,260 / 894,308 bytes, all > 10 KB.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py (the wave-1
  convention; fitted speech ends leave ≥ 0.6 s of tail in every
  segment, verified against timings.json).

## Claims audit (source.md, written before recording)
Dissolve is specified by behaviour, not formula: per-pixel random
selection weighted by opacity; no neutral colour (absence at
opacity zero is the identity); creates no new values. Photoshop
offers it in 32-bit mode; it is absent from the CSS blend-mode list
and from PDF — all checked against Adobe's blend-mode
documentation and the W3C Compositing & Blending L1 mode list
before recording. On-screen demos are computed in make_clips.py:
the coin-flip selection uses a fixed seed; the spray demo applies
the selection rule per pixel against the backdrop plate.

## Cards
Intro/outro cards generated on the Mac build; hue 66.2 (section
anchor, position 1) — intro == outro hue, title only, no episode
number. Cards visually verified on the VM before the build
("What is Dissolve?").

## Build
Mac build via build_all.py dissolve under /tmp/chaos-build-lock:
exit 0 (second run; the first run failed in build_umbrella's
portrait step because the build script's PATH put the regular
Homebrew ffmpeg — which has no libass subtitles filter — ahead of
ffmpeg-full; rerun with ffmpeg-full FIRST in PATH, per TOOLS.md).
Finals (with-intro-outro): landscape 216.233 s, portrait 216.300 s
— under the 300 s gate. 8 mov_text subtitle tracks in each final
(English default + ES/FR/IT/PA/PT-BR/PT-PT/ZH). HEADERS ==
panels.TITLES by construction. Finals pulled back to this folder
byte-verified (MD5 dc11673d91d9a93a75e74b0d42855e56 landscape,
32a5bfbc98751b71b35613d9258495aa portrait); Mac and VM subtitle
files byte-identical. clips/ remains on the Mac only (regenerable
via make_clips.py).

## Frame audit (landscape final; beat starts +1.0 s / +3.4 s)
- Beat 1 +1.0: header pill "The Mode That Refuses to Mix" over the
  neon-street backdrop plate, clean.
- Beat 1 +3.4: "The Blend Modes Atlas" overlay line with the
  lowercase sub-line, no overlap with the pill (gated).
- Beat 2 +1.0 / +3.4: coin mid-flip showing Cs, then the weighted-
  coin caption lines; header pill correct.
- Beat 3 +1.0: Normal-fade vs Dissolve-spray panels side by side,
  labels under each, spray computed per pixel — reads clearly.
- Beat 4 +1.0: the three crossed-out neutral candidates (white /
  mid gray / black) with the verdict line below; no clipping.

## Package
files/publishing/staging/blend-modes-section/ep134-dissolve/ —
dissolve-landscape.mp4 (copy of the with-intro-outro landscape
final, MD5-verified), thumbnail.png (frame at 6.5 s, 1280×720),
description.txt (chapters per chapters.md; Previous/Next links are
VIDEO_ID placeholders for the publishing side), subtitles/ with
all 16 files: the 8 plain SRTs plus 8 studio SRTs derived at
packaging by shifting every timestamp +10.000 s, each verified
against its plain source (same cue count; first cue exactly
+10.000 s). The regenerated English studio file is byte-identical
to the one make_subtitles.py produced.

## Flags
- None for this episode. Section-level flags (LFS objects for the
  new episodes' audio/plates are not yet in GitHub's LFS store;
  Mac commit daf1b9b awaits an interactive push) are tracked in the
  wave report to the parent.
