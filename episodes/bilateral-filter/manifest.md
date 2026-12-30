# What is a Bilateral Filter? — PREP manifest (RENDER-READY, NOT BUILT)

Episode 111 of 111 core episodes — closes the core series and
the Convolution section (Episodes 107–111); the open-ended Color
Spaces and Models atlas (Episodes 112–125) follows. PREP-ONLY pass, Dec 21, 2026, per
François's 09:58 EST pipeline change: every production INPUT is
complete and verified in this folder, in the exact state
build_all.py consumes (build_umbrella.py → make_subtitles.py →
join_umbrella.py). THE FINAL BUILD/JOIN WAS NOT RUN. This
folder's out/ is empty and NO bilateral-filter finals exist in
files/out/. To finish: run `python3 build_all.py bilateral-filter`
(or build.py here) on the Mac.

Card hue: hue(108) = ((108−1)×137.508) mod 360 = 313.4°.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(files/doc-review/ep111-bilateral-filter-script-draft-2026-12-20.md
— renamed from ep108- by the Dec 21, 2026 draft-file renumber
pass; content unchanged, re-verified after the rename), used
VERBATIM: 799 words by whitespace count (the draft's own count
says 783; counting method differs — the TEXT is byte-identical,
verified programmatically: panels.NARR == draft beats ==
script.md, all four beats). 4 beats: 1 The Blur That Stops at
Edges (10 sentences) · 2 Two Gaussians, One Weight (15) · 3 Two
Sigmas, and the Price (10) · 4 The End of the Kernel (10) —
sentence counts [10, 15, 10, 10] in every language. Beat 4's
close is François's original series-finale wording, restored in
the draft's Dec 21, 2026 final pass and recorded EXACTLY as
drafted: [series-finale close — REMOVED ENTIRELY Dec 30, 2026
on the owner's ruling; see the addendum at the end of this
manifest. The original wording survives only in the backup
noted there.] American "color" throughout.

PLACEMENT AUDIT (final 125-episode map, sections.json): the
narration's spoken cross-references were all re-checked against
the FINAL order and are CORRECT as drafted — Convolution Kernel
107, Gaussian Blur 108 (beat 3's "from three episodes ago" is
exactly right: 111−108), Sharpening 109, Edge Detection 110
(the preceding episode, per the draft's thread), Convolution =
five episodes (beat 4). Nothing in the spoken text needed
changing and nothing was changed.

## FLAGS (draft apparatus staleness — narration unaffected)
1. The draft's Draft-facts item (5) still says "The series
   itself now closes with Episode 108 (Rainbow)" and describes
   the close as a plain section close. SUPERSEDED by the
   draft's own Dec 21, 2026 final-pass note (Light moved up;
   Convolution closes the series; finale restored). The
   recorded narration carries the restored finale.
2. The draft's positional-correction note says "Gaussian Blur
   is Episode 96" — stale (that was an intermediate map; it is
   Episode 105 in the final map). The spoken line it corrected
   ("from three episodes ago") remains correct in the final
   map, so no re-draft was needed.
3. The draft header's placement history (Light section moves)
   is explanatory apparatus only; no spoken text depends on it.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py (audio/ holds the series-standard
0-byte beatN.mp3 placeholders the recorder maps from). Raw
takes: 69.48 / 85.80 / 82.32 / 71.40 s (1,132,772 / 1,393,892 /
1,338,212 / 1,163,492 bytes). Raw integrated loudness measured:
−22.64 / −22.77 / −22.52 / −22.84 LUFS (spread 0.32 LU — even
takes). Loudness NORMALIZATION to the series target (−16 LUFS /
TP −1.5) is applied by build_umbrella.py's measured loudnorm
chain at build time, as in every episode; it is not baked into
the takes. Fitted segment durations (atempo 0.92 + TAIL_PAD
{1: 0.43, 2: 0.45, 3: 0.34}, pads set from the ASR-measured
trailing tails 0.31 / 0.28 / 0.39 s so each join carries
≈0.73 s of air): 75.95 / 93.71 / 89.82 / 77.61 s; plain total
337.09 s. Chapters in chapters.md (intro 0:00, beats at 0:10 /
1:25 / 2:59 / 4:29).

## TIMINGS note (deviation, flagged)
timings.json was produced with make_timings.py's alignment
code, but the ASR pass ran the faster-whisper BASE model for
beats 1–3 and TINY for beat 4: the series-standard SMALL model
(and base, for beat 4) was OOM-killed repeatedly — the VM was
running many episode productions in parallel on Dec 21, 2026.
Sentence counts align exactly ([10, 15, 10, 10]) and word
onsets are monotone and sane. timings.json's source field
records this honestly. If finer anchors are wanted, re-run
`~/workspace/.whisper-venv/bin/python make_timings.py` here in
a quiet window; it overwrites timings.json in place and the
subtitles/panels re-derive from it at build.

## VISUALS note
make_clips.py (PIL + numpy + stdlib only, Mac-safe): a dark
photographic wall-and-door scene synthesized in numpy; the
Gaussian blur and bilateral filter shown are COMPUTED on the
scene in code (the edge smear and the edge preservation are
the real algorithms). Beat 2's two-Gaussian weight grids, beat
3's sigma dials / range-sigma→Gaussian crossfade / HDR
base-detail split / staircase artifact (quantized bilateral),
beat 4's family chips on their spoken words (Guided Filter,
Domain Transform, Fast Bilateral 2002) and the five-kernel
section recap under the series close. Sub-topic header per
beat (headers/, 8 PNGs, landscape + portrait, generated from
build_umbrella.py's own make_header). No planning language on
screen; Title Case headers. Clips rendered at full segment
length, 1280×720, 30 fps: beat1 76.03 s / beat2 93.80 s /
beat3 89.90 s / beat4 77.70 s. Encode note: beats 1–2 use
render()'s default x264 preset; beats 3–4 were encoded with
-preset veryfast after the default-preset encodes were
OOM-killed under the same parallel load (visually equivalent
at these settings; re-running make_clips.py restores the
default preset). Four beat-4 frames truncated by runtime
restarts (1458, 1915, 1987, 2191) were detected by PNG-trailer
check, re-rendered, and the clip re-encoded clean (ffmpeg
stderr empty). Spot frames read: beat 1 split view (edge
smear visible), beat 4 finale (cleaned scene + closing
lines) — both on-concept.

## COVER VERIFICATION (from the RENDERED cards, frames at 4.6 s)
- Landscape intro card (intro-card.mp4, 10.000 s, 473,588 B):
  "Episode 108" and "What is a Bilateral Filter?" seen
  exactly, Title Case. Saturated-pixel circular mean hue
  339.4° → implied base sting hue 26.0° (339.4 − 313.4),
  consistent with the series base (≈25–30°; Ep36 measured
  26.8°) — hue 313.4° OK.
- Portrait intro card (intro-card-portrait.mp4, 10.000 s,
  454,384 B): "What is a Bilateral Filter?" (title only, by
  design on portrait cards), mean hue 340.8° → implied base
  27.4° — own card confirmed, hue OK.
- Outro cards: outro-card-landscape.mp4 (6.000 s, 247,673 B)
  and outro-card-portrait.mp4 (6.000 s, 239,749 B), hue-rotated
  313.4° by build-tools/make_outro_cards.py.

## SUBTITLES / SCRIPTS
subtitles/: 8 SRTs (en 99 cues; es 91; fr 89; it 90; pa 82;
pt-br 86; pt-pt 86; zh 69) + bilateral-filter.en.studio.srt
(English pre-shifted by the 10.0 s card — first cue 00:00:10,000
verified). Translated scripts script.<lang>.md for all 7
languages — machine drafts, sentence-aligned [10, 15, 10, 10].
panels/beat1–4.ass burned-caption files generated from
panels.py against the fitted speech durations (build_umbrella
regenerates them identically at build).

## NON-SYNCING FILES FOR BULK MAC PUSH
Mac sync does NOT propagate these (standing sync lesson) —
push explicitly, byte-verified: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md,
script.<lang>.md (×7), chapters.md, subtitles/ (9 SRTs),
panels/ (4 .ass), headers/ (8 PNGs), plus the pipeline .py
files (build.py, build_umbrella.py, join_umbrella.py,
make_clips.py, make_subtitles.py, make_timings.py, panels.py),
source.md, manifest.md, audio-umbrella/ (4 takes) and clips/
(4 clips). frames_anim/ (10,123 PNGs) is build scratch and
does not need to sync — make_clips.py regenerates it.

## STATUS
RENDER-READY (prep-only). Not built, not joined, nothing in
files/out/. Blocked on nothing for the Mac build.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 111 (Convolution, Episodes 107–111, in the 125-episode final order). Card verifications and audit references in this file that cite Episodes 104–108 or the 108-episode map are pre-atlas records; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

---
TRIM + FIRST BUILD (Dec 30, 2026): the episode is now Episode 119
(Convolution 115–119 in the 172-episode order). Trimmed per
files/doc-review/convolution-prep-2026-12-29.md under the owner's
Dec 29, 2026 trim pattern, plus his Dec 30, 2026, 07:47 EST ruling
on the close specifically: "Trim the close out entirely."

- Narration 799 → 638 words (beats 179/174/172/113; sentence
  counts [10, 14, 9, 5] in all 8 languages). Count verified
  BEFORE recording, per the Dec 28 gate.
- THE CLOSE IS REMOVED, NOT REWRITTEN: beat 4's closing summation
  (the five sentences treating the end of the core as the end of
  the series — the fact-check register's 1 WRONG item) is deleted
  from narration, script.md, panels.py, make_subtitles.py's tables
  and every generated subtitle/script file. The episode ends on
  the kept line "…the kernel that writes itself, one pixel at a
  time." A drawn headline in make_clips.py that quoted the close's
  wording was replaced with a line from the kept narration ("A
  small grid of fixed numbers"). Verified: zero occurrences of
  the closing lines remain in any production file.
- One extra trim beyond the sketch: beat 3's final "Restraint…"
  sentence was dropped (−8 words) after the first takes paced
  slow enough to threaten the 5:00 gate; its drawn band went
  with it.
- All 4 beats re-recorded whole (Rueful Umbrella); timings re-run
  with the small ASR model on the Mac (the Dec 21 file was a
  fallback); subtitles regenerated in all 8 tracks.
- Cards regenerated title-only under hue scheme v2 (Convolution
  anchor 119.1°, position 5 → nominal 309.1°); intro == outro.
- Visual fixes at build: the audited beat-4 caption collision
  (caption ran into the fifth card box) is shrink-to-fit clear of
  x=880; the frame re-audit additionally found all four beat-start
  headlines sitting behind the header pill, so the Dec 27
  HDR_CLEAR = 3.0 gate was applied to the four opening headlines.
  Frame re-audit (incl. mid-transition and portrait frames) clean.
- Built on the Mac (make_clips explicit, then clean_all/build_all,
  serialized via /tmp/chaos-build-lock). Finals: landscape
  294.700 s, portrait 294.733 s, 8 subtitle tracks each — under
  the 5:00 gate. HEADERS verified == panels.TITLES before build.
- Pre-trim sources backed up in
  files/hidden_files/bilateral-filter-trim-backup-2026-12-30/
  (MD5SUMS.txt, verified).
- Packaged for staging at
  files/publishing/staging/convolution-section/ep119-bilateral-filter/
  (landscape master, thumbnail, description.txt, all 16 subtitle
  files — studio set via the +10.000 s shift, byte-verified).
  Staging dispatch goes through the parent agent.
