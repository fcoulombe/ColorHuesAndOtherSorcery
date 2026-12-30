# What is MicroLED? — PREP manifest (Ep65)

Goal: this episode must be re-creatable from scratch from this folder.
PREP-ONLY state (owner pipeline change, Dec 21, 2026, 09:58 EST):
every production INPUT is complete and verified in this folder, and
the build STOPPED before build_umbrella.py / join_umbrella.py.
NO finals were produced. To finish: run
`python3 clean_all.py microled 2>&1 | tee build-log.txt` then
`PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py microled 2>&1 | tee -a build-log.txt`
on the Mac, which consumes the inputs below exactly as they sit.

Episode: **65**, Screens section (58–66), between "What is Plasma?"
(64) and "What is Display Calibration?" (66). Numbering is the
COLOR-FIRST order (Dec 21, 2026): this episode was Ep29 under the
morning order. Card hue for the final number: hue(65) =
((65−1)×137.508) mod 360 = **160.5°** (applied automatically via
build-tools/sections.json).

## NARRATION (recorded, in audio-umbrella/)
Rueful Umbrella, pre-existing complete (4/4):
beat1 71.56 s / 1,166,180 B · beat2 79.48 s / 1,292,900 B ·
beat3 81.04 s / 1,317,860 B · beat4 74.92 s / 1,219,940 B.
The narration contains no episode-number references; its closing
line hands off to Display Calibration, still the next episode (66)
under color-first. Draft-hedge check (prep-notes): the narration
keeps the careful form "almost no burn-in to fear" — verified
against script.md at manifest time.
Loudness normalization is applied by build_umbrella.py's measured
loudnorm chain at build time (−16 LUFS / TP −1.5, series chain).

## TIMINGS (timings.json)
Sentence/word onsets for all 4 beats (speech ends: 77.152 / 85.870 /
87.804 / 80.913 s; sentence counts 9/13/12/12, matching script.md).
DEVIATION, flagged: timings produced with faster-whisper "base"
(greedy, char-anchored alignment) through make_timings.py — the
"small" model was OOM-killed repeatedly under VM-wide memory
contention; the timings.json source field documents this.

## VISUALS (clips/beat1–4.mp4, rendered and ffprobe-verified)
All four clips 1280×720, durations 78.60 / 87.20 / 88.90 / 82.23 s
(each ≥ its fitted segment; build trims). Rendered on the VM with a
frame-resumable driver (stock make_clips.py restarts a beat from
frame 0 and was OOM-killed repeatedly under fleet contention; the
driver renders only missing frames and disables the plate reader's
unbounded frame cache at runtime — episode code on disk untouched).

## CARDS — PENDING RENUMBER REGENERATION
The cards in this folder are the pre-renumber Ep29 cards (landscape
"Episode 29 / What is MicroLED?", portrait title-only; measured hue
279.6°/277.9°). The parent's color-first renumber pass is
regenerating cards for all moved episodes (Ep65 → hue 160.5°);
the regenerated cards must be verified from the rendered frames
and pushed before this episode is built. Card push held until the
parent's all-clear (Dec 21, 2026 renumber notice).

## SUBTITLES + TRANSLATED SCRIPTS
make_subtitles.py run: subtitles/microled.{en,es,fr,it,pa,pt-br,
pt-pt,zh}.srt (8 tracks; cues en 97, fr 91, es 86, it 83, pt-br 88,
pt-pt 83, zh 64, pa 79; plain tracks end 00:05:36,576) plus
microled.en.studio.srt (97 cues, +10.0 s card offset). Cue counts
verified from the files. Translated scripts script.{es,fr,it,pa,
pt-br,pt-pt,zh}.md present.

## NON-SYNCING FILES IN THIS FOLDER (bulk Mac push list)
timings.json, script.md, script.{es,fr,it,pa,pt-br,pt-pt,zh}.md,
subtitles/*.srt (9 files), manifest.md, source.md, and the four
cards (HELD — see CARDS above). Pushed Dec 22, 2026 (all but
cards), byte-verified.

## FLAGS / DEVIATIONS
- Timings generated with whisper "base", not "small" (see TIMINGS).
- Cards are pre-renumber Ep29 cards; regeneration pending.
- STOPPED before final build/join per the Dec 21, 2026 prep-only
  pipeline change: no out/ finals.

## TRIM + FIRST BUILD (Dec 29, 2026 — owner ruling: trim per screens-prep sketches, then build and stage)
- TRIM: narration 783 → 624 words (−159), verified narration-only BEFORE recording.
  Beat 1 (197→155): "On paper it is everything…" summary sentence cut; S3/S4 compressed.
  Beat 2 (196→155): "single enormous panel" and "picture is stunning" sentences cut; cabinets and halo sentences compressed.
  Beat 3 (201→159): wafer/test-and-repair elaboration compressed; shrink pair merged into one sentence; both mass-transfer routes untouched (they live in beat 4 and were kept whole).
  Beat 4 (189→155): vendor-promises sentence cut; Micro OLED aside compressed; both routes kept, wording tightened.
  Sentence counts now 8/11/11/11, aligned in all 8 subtitle languages (translations.json edited in step).
  No fact-check WRONG items existed for this episode; no other content changed.
- RE-RECORD: all 4 beats re-recorded whole (Rueful Umbrella) — no splices. Timings re-derived
  (faster-whisper small, serial, OMP/MKL threads = 1): speech ends 63.174 / 69.087 / 69.587 / 66.326 s.
  Anchors remapped in make_clips.py (B1 band A[8]→A[7]; B2 cabinets A[9]→A[8], band A[11]→A[9];
  B4 chip A[5]→A[4], recap A[7]→A[6], band A[11]→A[10]).
- COLLISION FIXES (make_clips.py only, Dec 27 patterns): M1 hdr_gate on all beat-start headlines
  incl. the beat-1 plate headline; M6 shrink-to-fit in chip(); (a) B1 chip + "Crystal, current,
  light" end-gated at the closing band line (M2/M5); (b) B2 "The Wall, 2018" chip moved right
  (830,96,1180,168)→(870,96,1240,168) (M3); (c) B3 "3840 × 2160 × 3" chip moved off the headline
  line to (280,290,690,362) (M3) and the closing line re-centred at x=640 with shrink-to-fit
  (was centred at 400, clipped at the left edge); (d) B4 "Not MicroLED: Micro OLED" chip moved
  right of the headline tail (280,96,1000,168)→(730,96,1240,168) (M3).
  Re-audit: 47 frames (every beat start at local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s + all five
  defect sites) — PASS, no collisions.
- CARDS: regenerated title-only (no episode number), v2 hue_for(microled) = 213.0°
  (Screens anchor 330.4°, position 8; measured on-card accent ≈ 240° with the artwork's
  +27° offset). Intro hue == outro hue; verified from rendered frames.
- BUILD: Mac, build lock held, clips rendered on the Mac (stock make_clips.py hardcodes the
  VM's /usr/share/fonts DejaVu paths; a scratch driver repointed the two font globals to the
  Mac's ~/Library/Fonts copies of the same fonts — episode source unchanged), stale beat clips
  deleted first, then clean_all.py microled + build_all.py microled (ffmpeg-full first in
  PATH): SUMMARY OK. Finals: landscape with-intro-outro 290.333 s, portrait 290.433 s —
  both ≤ 300 s; 8 mov_text subtitle tracks in each.
- PACKAGE: files/publishing/staging/screens-section/ep72-microled/ — landscape master
  (md5 dc5de613c124c28e44ba61cb8bccace4, verified against the Mac), 8 plain + 8 studio
  subtitle files (studio = plain + 10.000 s intro offset, verified), thumbnail.png
  (card frame at 6.5 s), description.txt (172 order: Previous Ep71 Plasma, Next Ep73
  Display Calibration — neither uploaded yet, master-playlist placeholders).
  NOT uploaded — staging package only.
- Pre-trim backup: files/hidden_files/trim-build-backup-2026-12-29/microled/ (MD5SUMS.txt).
