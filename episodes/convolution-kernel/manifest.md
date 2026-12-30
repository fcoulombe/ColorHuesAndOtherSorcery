# What is a Convolution Kernel? — build manifest (PREP-ONLY)

Goal: this episode must be re-creatable from scratch from this
folder. Full build (NOT run in this prep pass, per the owner's
Dec 21, 2026 prep-only order): `python3 build.py` here (chain:
make_clips.py → build_umbrella.py → make_subtitles.py →
join_umbrella.py) into `out/`.

STATUS (Dec 22, 2026, 05:40 EST): **RENDER-READY — prep
COMPLETE.** timings.json, all landscape clips and all subtitle
tracks are rendered and verified (below). No finals were built
in this pass: build.py / build_umbrella.py / join_umbrella.py
were NOT run, and files/out/ contains no convolution-kernel
file. Next step is the owner's build (Mac or VM):
`python3 build.py`.

Final flat position (definitive 125-episode map, Dec 21, 2026;
files/build-tools/sections.json): **Episode 107**, opening the
Convolution section (104–108, the last section of the series).
Card hue: hue(104) = ((104−1)×137.508) mod 360 = **123.3°**.

## VERIFIED IN PLACE

- **script.md** — narration verified VERBATIM against the
  owner-approved draft
  (files/doc-review/ep104-convolution-kernel-script-draft-2026-12-20.md):
  all 4 beat quotations byte-identical (794 words total;
  beats 198 / 190 / 188 / 218 words). Only the header differs
  (production header replaces the draft header, by design).
  panels.py NARR matches script.md on all 4 beats; panels
  DISPLAY sentence counts [12, 9, 10, 12]. Beat titles:
  1 Two Machines Called Filter · 2 The Slide, Step by Step ·
  3 A Table of Small Grids · 4 Keeping the Brightness, Minding
  the Border. American "color" throughout (the only "Colour"
  strings are ASS header field names in panels.py — a named
  exception).
- **source.md** — fact anchors carried from the draft (Wikipedia
  "Kernel (image processing)"), incl. the beat-2 flip/correlation
  precision promise and the withheld edge-handling modes.
- **Narration (Rueful Umbrella), audio-umbrella/** — 4 takes,
  sane durations (raw / fitted at ATEMPO 0.92):
  beat1 74.08 s (1,206,500 B) · beat2 69.96 s (1,140,452 B) ·
  beat3 76.08 s (1,238,372 B) · beat4 85.24 s (1,385,060 B).
  Analytic segment durations (fitted + TAIL_PAD
  {1: 0.30, 2: 0.19, 3: 0.34, 4: 0}): 80.82 / 76.23 / 83.04 /
  92.65 s; plain-cut total ≈ 332.7 s. (audio/ holds 1.00 s
  placeholder takes — not the production audio.)
- **Intro cards, verified from rendered frames at 4.6 s:**
  - intro-card.mp4 — 479,226 B, 10.00 s, 1280×720. Frame shows
    "Episode 104" and "What is a Convolution Kernel?" exactly,
    Title Case. Saturated-pixel circular mean hue 150.5° →
    implied base sting hue 27.2° (150.5 − 123.3), consistent
    with the series base (≈25–30° on produced cards) — hue OK.
  - intro-card-portrait.mp4 — 458,931 B, 10.00 s, 720×1280.
    Frame shows the title only (no episode number, by design
    on portrait cards), Title Case. Mean hue 150.9° → implied
    base 27.6° — own card confirmed, hue OK.
  - outro-card-landscape.mp4 — 248,534 B, 6.00 s, 1280×720.
  - outro-card-portrait.mp4 — 234,633 B, 6.00 s, 720×1280.
- **Subtitle inputs** — make_subtitles.py translation tables
  statically verified: all 8 languages (en, es, fr, it, pa,
  pt-br, pt-pt, zh) sentence-aligned to the English counts
  [12, 9, 10, 12] on every beat, so its alignment assertions
  pass. Outputs are produced once timings.json exists (below).

## COMPLETED IN THE FINISH PASS (Dec 22, 2026)

- **timings.json — WRITTEN** (15,023 B). make_timings.py's
  identical alignment code, one beat per process, with the
  model honestly recorded in the source field: beats 1-2 with
  faster-whisper BASE (parts from Dec 21, /tmp/ep104_tparts/),
  beats 3-4 with faster-whisper TINY (Dec 22, same-day
  precedent: Episodes 105/107/108) — the SMALL model was
  OOM-killed repeatedly under parallel VM load. Sentence
  counts [12, 9, 10, 12] match panels.DISPLAY. speech_end
  (fitted): beat1 80.022 s, beat2 75.761 s, beat3 82.500 s,
  beat4 92.304 s — all just under the fitted take durations,
  as expected. NOTE for a future refresh: re-running
  `~/workspace/.whisper-venv/bin/python make_timings.py` on
  an unloaded machine regenerates timings.json with small,
  unchanged format.
- **clips/ — RENDERED AND VERIFIED.** Landscape only
  (1280x720; portrait is derived by build_umbrella.py at
  build time — no clips/portrait/ step in this folder's
  code). Rendered frame-by-frame via a resumable chunk
  driver (/tmp/ep104drv/render_chunk.py + orchestrate.sh)
  running make_clips.py's own beat functions one beat at a
  time, because repeated runtime restarts and VM-wide
  contention (load 10-25) kept killing monolithic runs;
  every PNG was integrity-validated before its encode
  (0 bad frames at final encode), and every mp4 passed a
  full decode check:
  - plate-photo.mp4 — 355,013 B, 10.00 s, 1280x720 @ 24 fps
  - plate-texture.mp4 — 385,523 B, 10.00 s, 1280x720 @ 24 fps
  - beat1.mp4 — 2,331,074 B, 80.90 s @ 30 fps (analytic
    segment 80.82 s; difference is the +2-frame render pad,
    as coded in make_clips.render)
  - beat2.mp4 — 489,498 B, 76.33 s (analytic 76.23 s)
  - beat3.mp4 — 503,765 B, 83.13 s (analytic 83.04 s)
  - beat4.mp4 — 862,199 B, 92.73 s (analytic 92.65 s)
  Plain-cut clip total 333.10 s (analytic ~332.7 s + frame
  rounding). Spot frames eyeballed: beat 1 two-machines
  contrast and beat 4 border scene render as coded. Minor
  observation (as coded in make_clips.py, not a render
  defect): in beat 4's border scene the kernel grid's top
  row overlaps the header line; the title stays readable
  through the translucent red cells.
- **subtitles/ and script.<lang>.md — DONE.**
  `python3 make_subtitles.py` completed clean: 8 tracks
  (en 102 cues, fr 88, es 84, it 79, pt-br 83, pt-pt 83,
  zh 60, pa 76; all last-end 00:05:32,743) +
  convolution-kernel.en.studio.srt (102 cues, +10.0 s card
  offset) + script.{fr,es,it,pt-br,pt-pt,zh,pa}.md x7.

## STALE-PLACEMENT FLAGS (in the draft file, NOT in the episode)

script.md's narration was checked against the final map and
contains NO stale references: "the edge detectors, three
episodes from now" = Ep107 What is Edge Detection? ✓; beat 4's
"the most useful kernel of all is separable — and it is next"
= Ep105 What is Gaussian Blur? ✓ (Gaussian is separable);
"the filtering episodes" is generic (Filtering = Eps 97–101) ✓.
The DRAFT file's appended historical notes, however, contain
superseded placement claims that must not be recorded as fact:
its Dec 20, 2026 positional-corrections note says Convolution
is NOT the final section (a Light section at 100–108 follows)
and that Edge Detection is Episode 98 — both false in the
final map (Convolution 104–108 IS the last section; Edge
Detection is 107). The draft's own final renumbering note
already marks that passage historical. Earlier renumbering
notes (Ep 80 → 93 → 95 → 104) are likewise history only.

## NON-SYNCING FILES — bulk Mac push list (this folder)

Mac sync does not propagate these; push explicitly with byte
verification before the Mac build:
intro-card.mp4 · intro-card-portrait.mp4 ·
outro-card-landscape.mp4 · outro-card-portrait.mp4 ·
script.md · source.md · panels.py · make_clips.py ·
make_timings.py · make_subtitles.py · build.py ·
build_umbrella.py · join_umbrella.py · manifest.md ·
audio-umbrella/beat1–4.mp3 ·
timings.json · subtitles/*.srt (9 files) ·
script.<lang>.md x7 · clips/*.mp4 incl. plates (6 files).


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 107 (Convolution, Episodes 107–111, in the 125-episode final order). Card verifications and audit references in this file that cite Episodes 104–108 or the 108-episode map are pre-atlas records; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.
