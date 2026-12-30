# What is Display Calibration? — PREP manifest (Ep66)

BUILD RECORD (2026-12-29): TRIMMED + BUILT + PACKAGED for staging. Narration trimmed 805 → 612 words (all four beats re-recorded whole, Rueful Umbrella; timings re-derived, faster-whisper small). Corrections landed: beat-4 close now points to Projectors (Ep74); beat-1 ICC line "The profile gets its own episode later in the series" preserved verbatim per owner instruction (hard exception). Text fixes: M1 hdr_gate on all beat-start headlines + beat-1 plate text; M6 shrink-to-fit in chip(); beat-3 card footer/sub lines fitted inside their cards (footer collision fixed); beat-4 delta-E line end-gated before the closing band; beat-4 anchors remapped after the dropped sentence; "Then verify" chip box heightened 72→88 so its sub-line clears the border. Frame re-audit incl. mid-transition gate frames (local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 per beat): PASS. Finals: plain 271.93 s; with intro/outro 288.93 s in both orientations; 8 subtitle tracks embedded. Package: files/publishing/staging/screens-section/ep73-display-calibration/ (landscape master md5 0275ba55e2982869c05da7146b561a3d). Pre-trim backup: files/hidden_files/trim-build-backup-2026-12-29/display-calibration/. The PREP-ONLY note below is superseded.

Goal: this episode must be re-creatable from scratch from this folder.
PREP-ONLY state (owner pipeline change, Dec 21, 2026, 09:58 EST):
every production INPUT is complete and verified in this folder, and
the build STOPPED before build_umbrella.py / join_umbrella.py.
NO finals were produced. To finish: run
`python3 clean_all.py display-calibration 2>&1 | tee build-log.txt` then
`PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py display-calibration 2>&1 | tee -a build-log.txt`
on the Mac, which consumes the inputs below exactly as they sit.

Episode: **66**, Screens section (58–66) — the section closer,
after "What is MicroLED?" (65). Numbering is the COLOR-FIRST
order (Dec 21, 2026): this episode was Ep30 under the morning
order. Card hue for the final number: hue(66) = ((66−1)×137.508)
mod 360 = **298.0°** (applied automatically via
build-tools/sections.json).

## NARRATION (recorded, in audio-umbrella/)
Rueful Umbrella, pre-existing complete (4/4):
beat1 74.64 s / 1,215,332 B · beat2 75.76 s / 1,233,380 B ·
beat3 77.24 s / 1,257,188 B · beat4 86.08 s / 1,398,500 B.
The narration contains no episode-number references.
Loudness normalization is applied by build_umbrella.py's measured
loudnorm chain at build time (−16 LUFS / TP −1.5, series chain).

## TIMINGS (timings.json)
Sentence/word onsets for all 4 beats (speech ends: 80.783 / 82.043 /
83.609 / 93.261 s; sentence counts 12/11/12/12, matching script.md).
DEVIATION, flagged: timings produced with faster-whisper "base"
(greedy, char-anchored alignment) through make_timings.py — the
"small" model was OOM-killed repeatedly under VM-wide memory
contention; the timings.json source field documents this.

## VISUALS (clips/beat1–4.mp4, rendered and ffprobe-verified)
All four clips 1280×720, durations 81.50 / 82.73 / 84.33 / 93.63 s
(each ≥ its fitted segment; build trims); beat 4 additionally
passes a full ffmpeg decode with zero errors. Rendered on the VM
with a frame-resumable driver (stock make_clips.py restarts a
beat from frame 0 and was OOM-killed repeatedly under fleet
contention; the driver renders only missing frames and disables
the plate reader's unbounded frame cache at runtime — episode
code on disk untouched).

## CARDS — PENDING RENUMBER REGENERATION
The cards in this folder are the pre-renumber Ep30 cards (landscape
"Episode 30 / What is Display Calibration?", portrait title-only;
measured hue 52.8°/52.9°). The parent's color-first renumber pass
is regenerating cards for all moved episodes (Ep66 → hue 298.0°);
the regenerated cards must be verified from the rendered frames
and pushed before this episode is built. Card push held until
the parent's all-clear (Dec 21, 2026 renumber notice).

## SUBTITLES + TRANSLATED SCRIPTS
make_subtitles.py run: subtitles/display-calibration.{en,es,fr,
it,pa,pt-br,pt-pt,zh}.srt (8 tracks; cues en 90, fr 88, es 85,
it 89, pt-br 85, pt-pt 83, zh 64, pa 79; plain tracks end
00:05:41,596) plus display-calibration.en.studio.srt (90 cues,
+10.0 s card offset). Cue counts verified from the files.
Translated scripts script.{es,fr,it,pa,pt-br,pt-pt,zh}.md present.

## NON-SYNCING FILES IN THIS FOLDER (bulk Mac push list)
timings.json, script.md, script.{es,fr,it,pa,pt-br,pt-pt,zh}.md,
subtitles/*.srt (9 files), manifest.md, source.md, and the four
cards (HELD — see CARDS above). Pushed Dec 22, 2026 (all but
cards), byte-verified.

## FLAGS / DEVIATIONS
- **Beat-4 close is a lookahead that no longer lands next
  (François's call, narration untouched):** the close reads
  "Next, the light itself: what it is, and what the eye makes of
  it." Under color-first, the Projectors section (67–70) now
  intervenes before Light and Perception (71) — the line points
  past four episodes. Re-point/splice or keep as lookahead is
  his ruling; flagged in the Dec 21, 2026 color-first xref audit
  among the 4 structural lines.
- Terminology (prep-notes check, verified against script.md):
  the narration uses the trade term "spectrophotometer" for the
  spectrum-measuring instrument ("splits light into thin
  wavelength slices and reports the spectrum itself") — strictly
  a spectroradiometer in this context. Left as recorded; noted
  for François's awareness.
- Timings generated with whisper "base", not "small" (see TIMINGS).
- Cards are pre-renumber Ep30 cards; regeneration pending.
- STOPPED before final build/join per the Dec 21, 2026 prep-only
  pipeline change: no out/ finals.
