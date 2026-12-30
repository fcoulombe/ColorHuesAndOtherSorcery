# What is LCD and Mini LED? — Manifest (Ep68 in the 172 order)

## TRIM + BUILD — Dec 29, 2026 (owner ruling: trim per prep sketches, build, stage)

- **Trim**: narration 793 → **640 words** (beats 198/199/197/199 → 135/174/170/161;
  sentences 13/10/14/10 → 11/10/13/10). Beat 1 lost the roadmap + restatement
  sentences and the twisted-nematic second detail pass; beat 4's dimming/cost
  paragraph compressed; smaller compressions in beats 2–3. No fact-check WRONG
  items existed for this episode (25/25 claims correct); no other content changed.
  All translations (fr/es/it/pt-br/pt-pt/zh/pa) updated to match, sentence-aligned.
- **Re-record**: all 4 beats re-recorded whole (Rueful Umbrella), new raw takes
  57.12 / 65.92 / 68.68 / 61.24 s. Timings re-derived (faster-whisper base, greedy —
  the small model was OOM-killed under VM-wide parallel-job memory pressure, same
  fallback as the Dec 21 prep pass; documented in timings.json). Subtitles
  regenerated in all 8 tracks; anchors remapped.
- **Collision fixes** (Dec 27 patterns): M1 hdr_gate on all four headlines + beat-1
  plate text; M6 shrink-to-fit in chip(); beat 3 chips moved off the headline to the
  bottom row flanking the "Local dimming zones" label (M3), end-gated at A[9], iPad
  line moved into the closing band; beat 4 dimming chips end-gated at A[8] so the
  closing line owns its baseline (M2/M5). Post-build frame audit incl. mid-transition
  frames at every beat start: **no collisions remain**.
- **Cards**: regenerated title-only (no episode number), hue_for nominal 22.9°
  (Screens anchor 330.4°, position 4), measured on-card hue 47.5° intro = outro.
- **Build** (Mac, build lock held): make_clips explicit → clean_all → build_all.
  Finals: landscape with-intro-outro **294.90 s**, portrait **294.93 s** — both
  ≤ 300 s; **8 subtitle tracks** embedded in each.
- **Package**: `files/publishing/staging/screens-section/ep68-lcd-mini-led/`
  (landscape master md5 aa10009ac30b731744b856402e3a3370, 10,000,450 bytes,
  md5-verified after transfer; 16 subtitle files plain+studio; thumbnail.png;
  description.txt with Previous Ep67 / Next Ep69 on the master-playlist
  placeholder, both not yet uploaded).
- Pre-trim backup: `files/hidden_files/trim-build-backup-2026-12-29/lcd-mini-led/`
  (MD5SUMS.txt, 45 files verified).

# What is LCD and Mini LED? — PREP manifest (Ep61)

Goal: this episode must be re-creatable from scratch from this folder.
PREP-ONLY state (owner pipeline change, Dec 21, 2026, 09:58 EST):
every production INPUT is complete and verified in this folder, and
the build STOPPED before build_umbrella.py / join_umbrella.py.
NO finals were produced. To finish: run
`python3 clean_all.py lcd-mini-led 2>&1 | tee build-log.txt` then
`PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py lcd-mini-led 2>&1 | tee -a build-log.txt`
on the Mac, which consumes the inputs below exactly as they sit.

Episode: **61**, Screens section (58–66), between "What is CRT?"
(60) and "What is QLED?" (62). Numbering is the COLOR-FIRST order
(Dec 21, 2026): this episode was Ep25 under the morning order.
Card hue for the final number: hue(61) = ((61−1)×137.508) mod 360 =
**330.5°** (applied automatically via build-tools/sections.json).

## NARRATION (recorded, in audio-umbrella/)
Rueful Umbrella, pre-existing complete (4/4):
beat1 79.00 s / 1,285,220 B · beat2 77.64 s / 1,263,332 B ·
beat3 76.20 s / 1,240,292 B · beat4 72.20 s / 1,176,548 B.
The narration itself carries no episode-number references. (Other
episodes' narration refers to THIS episode as "twenty-nine" from
the pre-split map — those references are on the parent's approved
xref fix list for qled beats 2+4, oled beats 1+3, plasma beat 2.)
Loudness normalization is applied by build_umbrella.py's measured
loudnorm chain at build time (−16 LUFS / TP −1.5, series chain).

## TIMINGS (timings.json)
Sentence/word onsets for all 4 beats (speech ends: 85.413 / 83.913 /
82.370 / 77.957 s; sentence counts 13/10/14/10, matching script.md).
DEVIATION, flagged: timings produced with faster-whisper "base"
(greedy, char-anchored alignment) through make_timings.py — the
"small" model was OOM-killed repeatedly under VM-wide memory
contention; the timings.json source field documents this.

## VISUALS (clips/beat1–4.mp4, rendered and verified)
All four clips 1280×720, durations 86.67 / 85.20 / 83.63 / 79.27 s
(each ≥ its fitted segment; build trims), and all four pass a full
ffmpeg decode with zero errors. Rendered on the VM with a
frame-resumable driver (stock make_clips.py restarts a beat from
frame 0 and was OOM-killed repeatedly under fleet contention; the
driver renders only missing frames and disables the plate reader's
unbounded frame cache at runtime — episode code on disk untouched).
Beat4's encode was interrupted twice by VM runtime restarts and
re-encoded from the banked frames; the finished clip decode-checks
clean.

## CARDS — PENDING RENUMBER REGENERATION
The cards in this folder are the pre-renumber Ep25 cards (landscape
"Episode 25 / What is LCD and Mini LED?", portrait title-only;
measured hue 89.6°/89.7°). The parent's color-first renumber pass
is regenerating cards for all moved episodes (Ep61 → hue 330.5°);
the regenerated cards must be verified from the rendered frames
and pushed before this episode is built. Card push held until the
parent's all-clear (Dec 21, 2026 renumber notice).

## SUBTITLES + TRANSLATED SCRIPTS
make_subtitles.py run: subtitles/lcd-mini-led.{en,es,fr,it,pa,
pt-br,pt-pt,zh}.srt (8 tracks; cues en 100, fr 93, es 89, it 89,
pt-br 87, pt-pt 87, zh 63, pa 79; plain tracks end 00:05:34,445)
plus lcd-mini-led.en.studio.srt (100 cues, +10.0 s card offset).
Cue counts verified from the files. Translated scripts
script.{es,fr,it,pa,pt-br,pt-pt,zh}.md present.

## NON-SYNCING FILES IN THIS FOLDER (bulk Mac push list)
timings.json, script.md, script.{es,fr,it,pa,pt-br,pt-pt,zh}.md,
subtitles/*.srt (9 files), manifest.md, source.md, and the four
cards (HELD — see CARDS above). Pushed Dec 22, 2026 (all but
cards), byte-verified.

## FLAGS / DEVIATIONS
- Timings generated with whisper "base", not "small" (see TIMINGS).
- Cards are pre-renumber Ep25 cards; regeneration pending.
- STOPPED before final build/join per the Dec 21, 2026 prep-only
  pipeline change: no out/ finals.
