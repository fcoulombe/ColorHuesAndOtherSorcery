# Manifest — Episode 109 "What is Sharpening?" (slug: sharpening)

PREP-ONLY state, Dec 21, 2026 (François's prep-only ruling): every
production INPUT below is complete and verified. The final build/join
was NOT run — `out/` is empty and nothing was placed in `files/out/`.
Next step on the Mac: `build.py` (make_clips may be skipped — the
beat clips are already rendered and verified; build_umbrella +
make_subtitles + join_umbrella still need to run there, or run the
full chain and let it reuse/overwrite identical inputs).

## Render-ready checklist (all verified Dec 21, 2026)

- [x] **Script** — `script.md` (5,467 B). All four narration blocks
  (172 / 194 / 200 / 214 words, 780 total) match the approved draft
  `files/doc-review/ep106-sharpening-script-draft-2026-12-20.md`
  VERBATIM (whitespace-normalized substring check per beat).
  `panels.py` NARR matches the script narration exactly, all 4 beats.
- [x] **Source anchors** — `source.md` (2,292 B), carried from the
  draft's fact record; production flags honored (spoken 50–150% /
  0.5–2 px ranges are NOT printed on screen).
- [x] **Narration audio** — `audio-umbrella/beat1–4.mp3` (Rueful
  Umbrella takes): 66.72 s / 1,088,612 B; 78.52 s / 1,277,540 B;
  79.92 s / 1,299,812 B; 88.84 s / 1,442,660 B. Peaks ≈ −1.0 dBFS,
  RMS −21.7…−22.9 dB — sane and consistent across beats.
  (The `audio/` folder holds 0-byte placeholder MP3s — unused;
  `audio-umbrella/` is canonical.)
- [x] **Timings** — `timings.json` (14,466 B; atempo 0.92, ASR
  word timestamps). Sentence counts 8 / 11 / 11 / 11 and every
  sentence's `word_starts` count equals its DISPLAY word count —
  alignment verified programmatically. Speech ends:
  72.130 / 85.022 / 86.522 / 96.304 s.
- [x] **Beat clips (landscape, 1280×720, 30 fps)** — rendered and
  FULL-DECODE verified (ffmpeg null decode, no errors); spot frames
  checked visually (darkroom sandwich, three dials, over-sharpened
  plate all render as designed):
  - `clips/beat1.mp4` — 72.933 s, 2,230,448 B (2,188 frames)
  - `clips/beat2.mp4` — 85.833 s, 691,509 B (2,575 frames)
  - `clips/beat3.mp4` — 87.333 s, 661,574 B (2,620 frames)
  - `clips/beat4.mp4` — 96.633 s, 4,340,135 B (2,899 frames)
  Plates (1280×720, 10 s each) unchanged: plate-lake 7,115,868 B;
  plate-road 11,604,097 B; plate-over 1,813,843 B; plate-sharp
  1,204,135 B; plate-local 1,091,314 B; plate-blur 634,832 B.
  NOTE on portrait: this episode has NO `clips/portrait/` — by
  design. Portrait segments are derived in `build_umbrella.py` from
  the landscape segments (blurred pad + burned captions), so no
  separate portrait clips are a production input here.
- [x] **Intro / outro cards** — verified from frames extracted from
  the rendered card files themselves:
  - `intro-card.mp4` (landscape, 1280×720, 10 s, 473,768 B): shows
    "Episode 106" + "What is Sharpening?" (Title Case exact).
  - `intro-card-portrait.mp4` (720×1280, 10 s, 448,148 B): title
    only, NO episode number (per series rule).
  - Hue: `make_intro_cards.hue_for("sharpening")` = 38.3°
    (((106−1) × 137.508) mod 360 = 38.34°), the golden-angle
    rotation applied to the composed card; the sampled dominant
    accent hue on the rendered frames (≈65–70°) is consistent with
    that rotation over the base artwork.
  - `outro-card-landscape.mp4` (246,797 B) / `outro-card-portrait.mp4`
    (231,307 B), 6 s each, same hue rotation.
- [x] **Subtitles** — `make_subtitles.py` run clean. 8 tracks in
  `subtitles/`, all ending at 00:05:42,424 (342.4 s plain-cut
  timeline = sum of the four fitted segments):
  en 104 cues (8,125 B), fr 88 (8,255 B), es 87 (7,972 B),
  it 88 (8,143 B), pt-br 83 (7,756 B), pt-pt 84 (7,820 B),
  zh 60 (6,434 B), pa 81 (14,361 B); plus
  `sharpening.en.studio.srt` (104 cues, shifted +10.0 s intro card,
  8,125 B). Translated scripts written: `script.fr.md` (5,563 B),
  `script.es.md` (5,313 B), `script.it.md` (5,450 B),
  `script.pt-br.md` (5,244 B), `script.pt-pt.md` (5,276 B),
  `script.zh.md` (4,672 B), `script.pa.md` (11,916 B) —
  machine drafts, native-speaker review recommended (their own
  headers say so).
- [x] **Portrait caption files** — `panels/beat1–4.ass` generated
  from `panels.py` against the fitted speech durations
  (7,696 / 8,313 / 8,590 / 9,770 B); ASR-anchored cues confirmed.
- [x] **Build chain present** — `build.py`, `build_umbrella.py`,
  `join_umbrella.py`, `make_clips.py`, `make_timings.py`,
  `panels.py`, `make_subtitles.py` all in folder, Ep106 labelling
  consistent (incl. `EP_LABEL = "Episode 106"`).

## Render notes (VM incidents, for the record)

- The stock `make_clips.py` PlateReader caches whole plates in RAM
  (tail_from = 0.0) and was killed mid-beat twice on this contended
  VM (previous agent's run died at beat1 frame 1400/2188). Prep
  finished the clips with a /tmp driver that swaps in a disk-backed
  plate reader over raw RGB dumps of the SAME decoded plate frames
  — `make_clips.py` itself is unmodified, so the Mac build path is
  untouched. Beats were rendered one process at a time and
  `frames_anim/` was freed after each beat (now empty).
- One truncated frame inherited from an interrupted run (beat1
  frame 1588, broken PNG checksum) was detected, re-rendered, and
  the clip re-encoded and full-decode verified.

## Non-syncing files — push these to the Mac explicitly

Per the standing sync lesson, these do NOT propagate through Mac
sync and must be pushed in bulk with byte verification before the
Mac build:

- Cards: `intro-card.mp4`, `intro-card-portrait.mp4`,
  `outro-card-landscape.mp4`, `outro-card-portrait.mp4`
- `timings.json`
- `script.md` (and `source.md`, `manifest.md`)
- `subtitles/` — all 9 SRT files
- Translated scripts: `script.fr.md`, `script.es.md`,
  `script.it.md`, `script.pt-br.md`, `script.pt-pt.md`,
  `script.zh.md`, `script.pa.md`
- Also push (build inputs produced in this prep): `clips/beat1.mp4`,
  `clips/beat2.mp4`, `clips/beat3.mp4`, `clips/beat4.mp4`,
  `panels/beat1–4.ass`

## Flagged — stale placement reference (not propagated)

- `make_subtitles.py`'s docstring says "Created Dec 20, 2026, with
  the episode (Ep36 of the 101-episode order)". That placement is
  STALE — this episode is Episode 106 in the final 108-episode
  order. Flagged here only; the file was left as-is and the stale
  numbers are not recorded anywhere in this manifest as fact.
  (Other episode numbers in code comments — Ep20 pattern, Ep1/Ep2
  caption pilot, etc. — are historical notes about other episodes,
  not placement claims for this one.)

## Blocked / not done (by design)

- Final build + join NOT run (prep-only): no segments, no plains,
  no with-intro finals; `out/` empty; nothing in `files/out/`.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 109 (Convolution, Episodes 107–111, in the 125-episode final order). Card verifications and audit references in this file that cite Episodes 104–108 or the 108-episode map are pre-atlas records; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

---
DEEPER TRIM (Dec 30, 2026, owner's "Let's keep going" gate ruling): the Dec 30 trim build landed at 305.467 s — over the 5:00 gate — so a second pass cut 32 more words (635 → 603): Beat 1 S5 ("That is the first thing to understand about sharpening: it recovers nothing that was not captured.") and Beat 3's closing summary ("The dials interact, but the logic never changes: how much, how wide, and where not to."), with the same cuts in all 7 translation tables in make_subtitles.py. Beats 1 and 3 re-recorded whole (Rueful Umbrella), timings re-derived (faster-whisper small on the Mac; sentence counts now 7/10/9/8), make_clips anchors remapped (beat 1: sandwich scene now ends at new A[4], "No Detail Is Created" headline gated at A[3] with its own sentence, plate-scene indices shifted −1; beat 3: the closing band was removed with its sentence and the S9 band now runs to the beat end). All first-pass fixes preserved (beat-2 "identity, boosted" line, Title Case headlines, gating). New finals: 291.867 s landscape / 291.933 s portrait, 8 subtitle tracks each; frame audit PASS (9 landscape + 2 portrait frames). Pre-trim over-gate finals + sources backed up in files/hidden_files/sharpening-deeper-trim-backup-2026-12-30/ (MD5SUMS verified). Staging package: files/publishing/staging/convolution-section/ep117-sharpening/.
