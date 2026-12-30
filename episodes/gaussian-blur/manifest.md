# What is Gaussian Blur? — manifest (built; trimmed and rebuilt Dec 30, 2026)

## TRIM AND REBUILD — Dec 30, 2026 (supersedes the PREP-ONLY state below)

Owner ruling Dec 30, 2026, 02:45 EST: "Trim and rebuild Ep116 and
Ep118." Narration trimmed 779 → 627 words per
files/doc-review/convolution-prep-2026-12-29.md (beat 2 box-ripple
passage and beat 4 jobs catalogue cut; fact check found every claim
correct — no fact fixes). All four beats re-recorded (Rueful
Umbrella); timings.json re-derived with faster-whisper **small**
(the Dec 21 tiny fallback is gone); subtitles regenerated in all
8 tracks; make_clips anchors remapped. Visual fixes at build: the
Dec 27 header-pill gate (hdr_gate, HDR_CLEAR 3.0) applied to all
four beat-start headlines — the confirmed defect of the pill
covering the clip headline at beats 1 and 4 is fixed and
frame-verified — and the Sigma chip gained shrink-to-fit (its
sub-line overflowed the chip box). Cards unchanged (v2
title-only, verified from the rendered finals). New finals (Mac
masters, mirrored to this folder's out/): landscape-with-intro-
outro 298.20 s, portrait-native-with-intro-outro 298.30 s, 8
subtitle tracks each — under the 300 s gate. Pre-trim masters and
sources are backed up in files/hidden_files/gaussian-blur-edge-
detection-trim-backup-2026-12-30/ (MD5SUMS.txt, 153 files).
Staging package refreshed: files/publishing/staging/convolution-
section/ep116-gaussian-blur/ (16 subtitle files, studio set
derived +10.000 s and byte-verified against the shipped
en.studio.srt; measured chapters; Previous chain wired to
Ep115's staged ID 7F4d0IkCZ7I, Next on the Sharpening
placeholder).


Goal: every production INPUT for this episode, prepared and
verified in this folder, in the exact state `build_all.py`
consumes. Per the owner's Dec 21, 2026 pipeline change, the
final build/join was NOT run: no finals exist in this folder's
out/ and nothing was copied to files/out/.

Produced Dec 21, 2026 on the approved script draft
(files/doc-review/ep105-gaussian-blur-script-draft-2026-12-20.md),
used VERBATIM (verified programmatically: panels.NARR and
script.md match the draft's four narration blocks byte-for-byte;
779 words; beats 10/11/10/8 sentences). Final flat position:
**Episode 108**, Convolution section (107–111), between
"What is a Convolution Kernel?" (104) and "What is Sharpening?"
(106). Card hue: hue(105) = ((105−1)×137.508) mod 360 = 260.8°.
All cross-references in the narration check out against the
locked 125-episode map (last episode's kernel table, the
aliasing episodes before, edge detection later in the section,
the bilateral filter closing the section, sharpening next) —
no stale placement, nothing rewritten.

## INPUTS IN PLACE

- script.md — final, verbatim (above). source.md — fact
  anchors + the draft's production rules.
- Narration: audio-umbrella/beat1–4.mp3, Rueful Umbrella
  (avocado_v2:vd2_somber_umbrella) via
  build-tools/umbrella_record.py. Raw takes 71.24 / 83.84 /
  79.84 / 79.88 s (1,161,188 / 1,362,788 / 1,298,660 /
  1,299,428 bytes). Fitted at ATEMPO 0.92: 77.43 / 91.13 /
  86.78 / 86.83 s. Loudness normalization (−16 LUFS / TP −1.5,
  compressor + measured loudnorm + room-tone bed) is applied
  by build_umbrella.py's chain at build time — it is not a
  separate prep file in any episode of this series.
- timings.json — ASR sentence/word anchors for all 4 beats
  (speech_end 77.196 / 90.978 / 86.543 / 86.522 s; sentence
  starts monotonic, verified). DEVIATION, flagged: the ASR
  model is faster-whisper **tiny**, not the series' small —
  small was OOM-killed six times on the VM while ~15 parallel
  production jobs oversubscribed its memory (Dec 21, 2026).
  Alignment code is make_timings.py's own (patched in place
  for the ASR's "2400" token: 2100–9999 now expand as
  hundreds, matching the spoken "twenty-four hundred").
  timings.json's source field records this. If the owner
  wants small-model anchors, delete timings.json and re-run
  make_timings.py on the Mac before building — nothing else
  depends on the model choice.
- TAIL_PAD {1: 0.48, 2: 0.57, 3: 0.48} (measured fitted
  tails 0.24 / 0.15 / 0.24 s → joins of ≈0.72 s of air),
  set identically in panels.py, build_umbrella.py and
  make_clips.py. Segment durations: 77.91 / 91.70 / 87.26 /
  86.83 s; plain total 343.70 s (subtitle last cue ends
  00:05:43,704 — agreement check passed). Projected final
  with cards: ≈360.7 s.
- panels/beat1–4.ass — burned portrait captions, rendered
  from panels.py against the fitted speech durations.
- headers/header-{landscape,portrait}-beat1–4.png — topic
  headers, rendered with build_umbrella.make_header's exact
  code (the build regenerates them identically).
- Subtitles: subtitles/gaussian-blur.{en,es,fr,it,pa,pt-br,
  pt-pt,zh}.srt — exactly 8 tracks (no Hindi), timed against
  the plain cut; cue counts en 101, fr 95, es 90, it 89,
  pt-br 88, pt-pt 89, zh 59, pa 81; plus
  gaussian-blur.en.studio.srt (pre-shifted by the 10 s card).
  Translated scripts script.{fr,es,it,pt-br,pt-pt,zh,pa}.md —
  machine drafts, sentence-aligned [10,11,10,8] in every
  language (asserted by make_subtitles.py).
- chapters.md — 0:00 Intro, beats at 0:10 / 1:27 / 2:59 /
  4:26 on the joined timeline.
- Cards: intro-card.mp4, intro-card-portrait.mp4,
  outro-card-landscape.mp4, outro-card-portrait.mp4 —
  generated by build-tools/make_intro_cards.py /
  make_outro_cards.py at hue 260.8°.

## COVER VERIFICATION (from the rendered cards, frames at 4.6 s)

- Landscape intro card: "Episode 105" and "What is Gaussian
  Blur?" read exactly, Title Case. Saturated-pixel circular
  mean hue 288.8° → implied base 28.0° (288.8 − 260.8),
  consistent with the series base (≈25–30° on produced
  cards) — hue OK, right episode.
- Portrait intro card: "What is Gaussian Blur?" only (title
  only, no episode number, by design), mean hue 287.6° →
  implied base 26.8° — own card confirmed.

## VISUALS

Cinematic-first: the series lake/road plates carry the scene
phases and are processed with REAL Gaussian operations (PIL
GaussianBlur / separable 1D passes / noise + blur / FIND_EDGES
on the blurred plate / original-vs-blurred difference panels);
the genuinely diagrammatic material is drawn (bell over the
weight-shaded 3×3 grid, box-vs-bell profiles, sinc-vs-Gaussian
frequency responses, the 49×49 cost grid, the 6-8-10 triangle,
the sigma slider). Chips land on their spoken words via
timings.json word onsets (Gaussian Function, Carl Friedrich
Gauss, Sigma, Low-Pass Filter, Separable, Laplacian of
Gaussian). Draft flags honored: the integer 3×3 grid is
labelled "The Bell, Sampled — an Approximation of the Exact
Gaussian" on screen, never the exact Gaussian; no ranges are
printed as standardized; American "color"; Title Case
headers; no planning language on screen.
Frame-verified on the VM: 22 sample frames across every
phase of all four beats were rendered and read (bell/grid,
frequency curves, separable passes on the lake, noise
reduction); two chip boxes found clipping their sub-line were
tallened (72→88 px) and the affected phases re-sampled.

## CLIP RENDER STATUS — the one open item

make_clips.py itself is final and frame-verified (above), but
the full 30 fps render of clips/beat1–4.mp4 (~10,300 frames)
did not complete on the VM: with ~17–27 parallel production
jobs sharing 1.5 CPUs, frames rendered at ~4 s each and
earlier full attempts were OOM-killed. A resumable render
loop (_render_loop.sh, kept in this folder; skips beats whose
clip already matches seg_dur) rendered 68 of beat 1's 2,340
frames in its first ~12 minutes before this prep session
ended; partial frames are in frames_anim/. Resume it with
./_render_loop.sh, or ignore it and let the Mac render.
This does NOT block the Mac build: build.py's first step is
make_clips.py, which re-renders all clips from scratch on
the Mac regardless — the VM clips are an intermediate, not a
build input. If the loop finishes, clips/beatN.mp4 will sit
at 77.91 / 91.70 / 87.26 / 86.83 s (±0.6 s check in the loop).

## NON-SYNCING FILES (push explicitly for the Mac build)

Mac sync does not carry these — they must be pushed with
byte verification before building: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md,
script.{fr,es,it,pt-br,pt-pt,zh,pa}.md, chapters.md,
manifest.md, and the subtitles/ folder (9 SRTs). Everything
else (*.py, audio-umbrella/*.mp3, panels/*.ass, headers/*.png,
clips/plate-*.mp4) travels in the normal sync scope.

## DEVIATIONS FROM THE DRAFT

None in the narration. Two production deviations, both
flagged above: (1) timings.json ASR model tiny instead of
small (VM OOM contention); (2) full VM clip render left
incomplete (contention) — Mac build unaffected, it
re-renders clips itself.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 108 (Convolution, Episodes 107–111, in the 125-episode final order). Card verifications and audit references in this file that cite Episodes 104–108 or the 108-episode map are pre-atlas records; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

---
BEAT-4 CLIP FIX (Dec 23, 2026): clips/beat4.mp4 is now rendered, completing this episode's build inputs. The retry driver had exhausted its 3 attempts on a code bug, not an OOM: make_clips.py beat4() line 597 computed `bl + edges[..., None] * u * 1.4`, but `edges` — PIL FIND_EDGES applied to the RGB plate — is already a (720,1280,3) array, so `[..., None]` made it 4-D and the add threw `ValueError: operands could not be broadcast together with shapes (720,1280,3) (720,1280,3,1)`. The branch only executes for t > A[2]+1.0 = 23.24 s (frame 698), which is why frames 0–697 rendered fine and every attempt died in chunk [600,720). Fix: dropped the `[..., None]` (one-line change; the file's only other `[..., None]`, line 234, operates on a genuine 2-D luminance array and is correct). Beat 4 rendered in 120-frame chunks in fresh processes (driver's chunk_render.py pattern, serial, thread-capped): 2607 frames, encoded with render()'s own ffmpeg settings. Verified: duration 86.90 s (segment = audio 79.88 s / 0.92 = 86.826 s; timings speech_end 86.522 s), full decode clean, frames spot-checked at t=24/30 (the previously crashing scene — blurred lake with the edge composite), t=50, t=70 and t=85 (sharpening panels + closing band). clips/beat4.mp4 (23,931,280 B) pushed to the Mac byte-verified (bytes_written == VM size); the fixed make_clips.py travels in the normal *.py sync scope. Episode moved C → A in the mega-build ready list (A 67 / C 10). Episode NOT rebuilt — the Mac build remains François's run.
