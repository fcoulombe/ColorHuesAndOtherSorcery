# Episode 9 — What is a LUT? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 9**. The episode is NEW material inserted
Dec 3, 2026 (owner-approved restructure): the old Episodes 9+
shifted +1, so this episode sits between Episode 8 (sRGB texture)
and Episode 10 (BT Standards). Card hue follows the DISPLAY number:
hue(9) = 20.1° (golden-angle table in build-tools/make_intro_cards.py).

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep9-lut-script-draft-2026-12-03.md), used
VERBATIM — no wording changes were needed in production (711 words,
4 beats: 1 Compute it once, look it up forever · 2 One dimension,
then three · 3 Table or math? · 4 The look in a file; 9/9/8/12
sentences). "lut" is spoken as a word; DISPLAY carries "LUT" via
panels.DISPLAY replacements, as are sRGB / RGB / GPU / HD / 1D / 3D.
The manuscript has NO LUT coverage; the matching book section (SDR
tab) stays an unapproved draft in files/doc-review/ — the Google Doc
was NOT touched (the owner approved the EPISODE only). Factual
anchors are in source.md (Wikipedia "3D lookup table": lattice
definition, trilinear default / tetrahedral alternative, 33³ =
35,937 entries ≈ 210 KB at 16-bit, 65³ = 274,625 ≈ 1.6 MB, 10-bit
log input → display buffer, GPU 3D-texture sampling).

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 3, 2026 via
  build-tools/umbrella_record.py. Raw durations 55.40 / 70.04 /
  71.20 / 69.32 s; fitted (atempo 0.92) 60.22 / 76.13 / 77.39 /
  75.35 s.
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length): beat 1 — a pixel stream passes a MATH block (matrix +
  curve visibly working per pixel, operations counter climbing),
  then a TABLE block whose grid is written ahead of time
  ("computed once") and afterwards costs one read per pixel; the
  scene widens into the film DI chain (film → scanner → grading →
  printer → film out) with one .cube file travelling it, each
  machine's picture taking the graded look as the file arrives.
  Beat 2 — the sRGB curve freezes into stored samples and three
  per-channel 1D table rows; a matrix's cross-channel arrows show
  why one list per channel is not enough; the rows extrude into a
  real animated 3D lattice (density stages labelled 17³ / 33³ /
  65³) with an input colour glowing inside one highlighted cell; a
  magnified cell shows the TRILINEAR blend of its 8 corners, then
  the TETRAHEDRAL blend of 4 (Kuhn tetrahedron), each with its
  blended output chip; a flat log frame enters the cube and a
  graded frame exits into a display outline ("input: 10-bit log").
  Beat 3 — a two-column ledger building in sync: MATH (exact smooth
  curve; a live gamma slider reshaping the curve; a zero memory
  gauge) vs TABLE (a pixel burst at one read; a matrix→curve→tone
  map chain collapsing into one cube; a GPU sampling the cube as a
  3D texture past 60 fps plus a display controller's own LUT; three
  "no formula" feeders — measured data, film stock, a colourist's
  grade). Beat 4 — one .cube file travels: colourist panel →
  email → film-stock emulation + a show's signature grade → a film
  set (recorded feed stays log-flat, the monitor blooms into the
  show LUT) → a grey-box game level whose boxes take the mood grade
  as the file drops in → a photographer's preset; then the limits
  in the same visual language: a frozen cube whose slider will not
  move (a second cube bakes beside it), a table that cannot see the
  picture, a coarsening lattice breaking a gradient into bands, and
  a colour outside the cube stopping at its wall, unanswered;
  closing frame: the file between "engineering" and "art".
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets).
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 86, fr 80, es 78, it 77, pt-br 73, pt-pt 75,
  zh 63, pa 70), all sentence-aligned 1:1 with the English
  (9/9/8/12 sentences per beat). Translated scripts
  script.<lang>.md exist for fr/es/it/pt-br/pt-pt/zh/pa
  (machine-draft header). NO Hindi track (Ep8/Ep12 precedent;
  Hindi is the owner's separate call). Translated DUBS were not
  recorded (separate later step, series-wide).
- Intro/outro cards at hue 20.1° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first).
- TAIL_PAD = {1: 0.36, 2: 0.43, 3: 0.45} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.37 / 0.30 / 0.28 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep8/Ep12) — never bare
  digital silence.

## Audio-chain fixes baked into this folder's build_umbrella.py
Two timestamp defects in the inherited chain surfaced on these
takes and are fixed at the source (comments in the file carry the
full story): (1) loudnorm's output PTS runs ahead of its sample
count (up to ~0.1 s), so the narration chain now ends
`apad,atrim,apad=whole_dur` — the segment narration is sample-
exact; (2) the segment encodes trim BOTH streams to the segment
length in the graph and run the mux with 0.3 s of headroom
(`-t d+0.3`): with `-t == d` ffmpeg ended the encode on the
video's last frame and dropped the AAC frames still queued in
the audio encoder — up to ~0.1 s of the bed-carried tail, which
the plain assembly then backfilled with digital silence at the
join (measured 69–104 ms exact-zero holes at the joins before
the fix). The portrait pass also leads its audio chain with
`aresample=48000:async=1` + asetpts rebase, so the segments'
baked-in PTS drift is re-laid on a uniform grid instead of
shifting the tail early. The Mac rebuild uses this same file.

## Dec 3, 2026 — production + VM verification

Full chain run on the VM (make_clips → build_umbrella →
make_subtitles → join_umbrella): segments 60.577 / 76.560 /
77.841 / 75.348 s; plains 290.35 s landscape / 290.39 s portrait;
finals with intro/outro 307.37 s landscape (video 307.37 / audio
307.38) / 307.43 s portrait (video 307.43 / audio 307.41), each
h264 + AAC stereo 48 kHz + exactly 8 mov_text subtitle streams
(EN first/default). Loudness −15.93 LUFS landscape / −15.95 LUFS
portrait integrated, TP −3.20 / −3.24 dBTP. Join zero-run scan
(exact-zero runs > 1 ms, whole plain): landscape — NONE at any
join; portrait — joins 1 and 2 clean, one residual 4.12 ms run
at join 3 (215.03 s in the plain; a sub-frame concat rounding
inside the −55 dBFS bed during the designed 0.73 s pause —
inaudible, noted for the record). Frame-verified in the finals:
intro card at hue 20.1°, beat 1 MATH/TABLE blocks + DI chain,
beat 2 lattice + magnified trilinear/tetrahedral cell + log-in/
display-out, beat 3 ledger + feeders, beat 4 set/game/banding/
outside-the-cube, portrait persistent banners + burned captions
in the MarginV 330 zone. Chapters: 0:10 Compute it once, look it
up forever / 1:11 One dimension, then three / 2:27 Table or
math? / 3:45 The look in a file (chapters.md). NOT LAUNCHED —
launch is the owner's call (weekly cadence; the publishing
checklist instance is a separate step). The owner's Mac rebuild
owns the deliverable finals: `python3 clean_all.py ep9-lut`
then the PATH-prefixed `build_all.py ep9-lut`.

## Dec 5, 2026 — stand-line fix + YouTube publication

Owner review of the first (Unlisted) staging caught a defect in
beat 3's "Table or math?" panel: the display-controller monitor
icon carried a dangling stand line — a single `dr.line` call in
make_clips.py drawing a short vertical stroke beneath the monitor
box, down toward the frame's bottom edge, where it read as a stray
line running off-screen. The call was deleted (one line removed,
nothing else in the scene touched); beat 3 was re-rendered and the
episode rebuilt — Mac deliverable finals verified clean (307.33 s
landscape / 307.43 s portrait, 8 subtitle streams each), and a
frame pixel-diff against the pre-fix cut shows exactly 20 px
changed: the line's footprint and nothing else. The defective
staging (https://youtu.be/2SVXup2ebbo) was deleted before
publication. Ep9 went live on YouTube Dec 5, 2026 as
https://youtu.be/qQNFbNNG40I (Public; playlist PLWO5bX6m1JgA
append-at-END, public order verified Ep1 → Ep9 with Ep9 last;
Ep8's description gained its Next line and Ep8's end screen
re-pointed to Ep9; all 8 subtitle tracks published and present in
the CC menu). Feed launch stays Wed Dec 16, 2026.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 52 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
