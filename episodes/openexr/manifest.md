# What is OpenEXR? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

This is **Episode B of the Ep21 split** (owner Decision F, Dec 20,
2026): the combined "What is HDR Color Data?" episode measured
≈75% half float / ≈25% OpenEXR, so OpenEXR became its own episode.
Produced Dec 20, 2026 under the owner's production order ("Produce
both episodes now") on the approved draft
(files/doc-review/ep22-openexr-script-draft-2026-12-20.md), used
verbatim. Final flat position (Dec 20, 2026, evening — FINAL ORDER,
plan of record: doc-review/optics-light-split-plan-2026-12-20.md):
**Episode 51**, in the Image Codecs section, immediately before
BC6H (52), with RGBM at 50. Card hue follows the display number:
hue(51) = ((51−1)×137.508) mod 360 = 35.4°. The cards were
regenerated at 35.4° in the split pass and verified from the
rendered frames ("Episode 51 / What is OpenEXR?"); the episode was
re-joined on the new cards in the same pass.

STATUS (Dec 20, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/. Mac finals remain the canonical masters
under the standing workflow; the sync cron does not carry this
folder's cards/timings/subtitles — they are pushed manually in the
split pass.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(files/doc-review/ep22-openexr-script-draft-2026-12-20.md), used
VERBATIM (790 words, 4 beats: 1 A Format from a Film Studio ·
2 As Many Channels as the Work Needs · 3 Scan Lines, Tiles, and
Deep Pixels · 4 Squeezed Without Loss, and the Shape That Comes
Back; 7/7/9/15 sentences). Only ≈11% of the narration is carried
over from the combined Ep21; the rest is new writing for this
episode. Facts are anchored in source.md (OpenEXR Technical
Introduction; SMPTE ST 2065-4; the draft's Draft facts flag three
source disagreements, none silently resolved). "Open E X R",
"E X R", "Aces", "Piz", "B forty-four", "P X R twenty-four" and
"D W A" are the TTS spellings in panels.py (NARR form); the
caption form (DISPLAY) shows OpenEXR / EXR / ACES / Piz / B44 /
PXR24 / DWA. Spelling follows the owner's Dec 20, 2026 rule:
American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 20, 2026 with
build-tools/umbrella_record.py — ALL NEW (no narration is reused
from the combined episode's takes; the ≈11% verbatim sentences
were re-recorded as part of their new beats). Raw takes 63.16 /
65.96 / 66.08 / 104.12 s; fitted at ATEMPO 0.92. ASR speech ends
68.435 / 71.326 / 71.543 / 112.826 s (fitted) → TAIL_PAD
{1: 0.51, 2: 0.36, 3: 0.45} brings the first three joins to
≈0.73 s of air, bridged by the room-tone bed exactly as in the
neighbours' build_umbrella.py. Loudness: the series chain
(compressor + measured loudnorm + delivered-domain trim),
−16 LUFS / TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic register, no
people, no readable text): plate-stage.mp4 (film stage — carried
over from the combined Ep21 folder, where it backed the OpenEXR
material), plate-scanner.mp4 (film scanner, generated for this
episode), plate-suite-vfx.mp4 (VFX compositing suite, generated
for this episode). Programmatic overlays carry the information:
the OpenEXR / Academy Award / ACES chips land on their spoken
words (timings.json word onsets); beats 2–3's channel stack,
header notebook, layout diagrams and deep-pixel sample list are
genuinely diagrammatic and stay drawn; beat 4's compression shelf
draws Piz's 35–55% band, B44's fixed 44%, PXR24's 32→24 trim and
DWA's quality dial over the scanner plate, then the drawn
Radiance RGBE shape card for the closing callback (shape only —
the mechanism is RGBM's own episode).

## FINALS (verified Dec 20, 2026; rebuilt and re-verified in the split pass)
- out/openexr-episode-landscape-with-intro-outro.mp4 — 343.73 s,
  1280×720, 25,542,596 bytes, exactly 8 subtitle tracks (en
  default; es/fr/it/pa/pt-br/pt-pt/zh), collected to files/out/.
- out/openexr-episode-portrait-native-with-intro-outro.mp4 —
  343.76 s, 720×1280, 18,425,807 bytes, exactly 8 subtitle tracks,
  burned captions, collected to files/out/.
- Segments (plain cuts): 69.23 / 72.08 / 72.37 / 113.22 s;
  plain totals 326.71 s landscape / 326.73 s portrait.
- Chapters in chapters.md. Subtitle files in subtitles/
  (8 SRTs + the English Studio SRT) and translated scripts
  script.<lang>.md — machine-draft translations, sentence-aligned
  [7,7,9,15] in every language.

## KNOWN ITEMS
- RESOLVED in the split pass: the first build's embedded English
  track and two clips' drawn lines predated the owner's "color,
  not colour" ruling, and the first build's clips carried three
  layout defects (beat-2 channel-row type labels clipped at the
  right edge; beat-4 compression-shelf label collisions; beat-1's
  long band line overflowing both frame edges — root cause: the
  text helper's right/left anchors were unimplemented). All four
  clips were re-rendered with the fixed helper and the corrected
  sources, the episode was rebuilt end to end, and the fixes were
  frame-verified (channel rows, compression shelf, band line all
  inside the frame; "Color" spelling throughout). Minor legibility
  note for the owner's review: two grey secondary notes in beat 4
  ("16 scan lines at a time", "Serves flat artwork") sit over a
  bright band of the scanner plate.
- The closing handoff was RECORDED AS DRAFTED ("And that is where
  RGBM comes in") and names RGBM as the next episode; in the final
  order RGBM (50) PRECEDES OpenEXR (51) and BC6H (52) follows it,
  so the handoff is inverted. Flagged in the split-pass positional
  audit for the owner's call — no splice applied in this pass.
- Dec 30, 2026 — TRIM + HANDOFF FIX (owner ruling Dec 30, 2026,
  02:45 EST: "Trim Ep94 and fix the handoff in one pass").
  Narration 790 → 657 words (beats 138/125/143/251; sentence counts
  7/6/9/17); all four beats re-recorded whole (Rueful Umbrella),
  timings re-derived (small-model ASR; every sentence's ASR word
  count matches DISPLAY exactly), subtitles regenerated in all
  8 tracks, word_start anchors re-verified (OpenEXR / Academy /
  ACES land on their words). The inverted close was replaced with
  the corrected draft text from
  doc-review/ep50-openexr-script-draft-2026-12-20.md: the close now
  looks back ("That was RGBM. This format never has to smuggle.")
  and hands off to BC6H ("The section's last word belongs to the
  range the hardware compresses itself — and that is where BC6H
  comes in."). Zero occurrences of the old line remain in
  narration, subtitles, or translations. Dec 27 header-pill gate
  (HDR_CLEAR 3.0) applied to all four beat-start headlines;
  frame-audited at every beat start incl. mid-transition frames —
  pill and headline never coexist. Beat 2's stereo-views sentence
  was cut with its drawn block. Built on the Mac: landscape
  293.933 s, portrait 294.033 s, 8 subtitle tracks each — under
  the 5:00 gate. Package refreshed at
  publishing/staging/image-codecs-section/ep94-openexr/ (16
  subtitle files; studio SRTs derived +10.000 s, EN derivation
  byte-identical to the build's own studio file). Pre-trim backups:
  files/hidden_files/openexr-trim-backup-2026-12-30/ (VM) and
  ~/src/ColorScienceBook/.openexr-trim-backup-2026-12-30/ (Mac).
