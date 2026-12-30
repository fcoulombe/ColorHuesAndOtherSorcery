# Episode 54 — H.265 — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. The owner's Mac mega build runs build_all.py, which consumes
exactly the inputs verified below; no finals are built on the VM
(prep-only mode, Dec 21, 2026).

Displayed as **Episode 54** (Video Codecs section, Episodes 52–57;
renumbered from 79 in the COLOR-FIRST order, Dec 21, 2026 — the
renumber pass regenerates the intro/outro cards; card hue follows the
DISPLAY number: hue(54) = 87.9°, golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 22, 2026): PREP COMPLETE, render-ready. Everything the
Mac build needs is in this folder and verified as listed below;
`out/` is intentionally absent.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM — panels.py NARR diffed against script.md on Dec 21, 2026:
all four beats match exactly (849 words; 4 beats: 1 Half the Bits,
Same Picture · 2 The Coding Tree Unit · 3 The Four K and HDR
Landing · 4 The Licensing Thicket; 8/9/12/9 sentences). No spoken
episode numbers and no placement references, so the renumber
invalidates nothing and no re-recording is needed.

## Verified inputs
- Narration takes audio-umbrella/beat1–4.mp3 (Rueful Umbrella),
  raw takes −21.70 / −22.45 / −23.10 / −22.84 LUFS integrated,
  TP −0.88…−1.39 dBTP; build_umbrella's measured loudnorm chain
  targets −16 LUFS / −1.5 dBTP at build time.
- timings.json — ASR word onsets (faster-whisper; the "base" model
  was substituted under VM memory pressure on Dec 21, 2026 after the
  "small" model was OOM-killed twice; the source field in
  timings.json records this).
- clips/beat1–4.mp4 — 1280×720 animated clips rendered at full
  segment length: 64.77 / 76.13 / 103.70 / 102.87 s
  (ffprobe-verified, moov intact). Portrait segments are derived by
  build_umbrella from the landscape segments (this fork's design;
  no separate portrait clips exist, as in the produced rgbm/bc6h
  folders).
- subtitles/ — 8 language SRTs (en, es, fr, it, pa, pt-br, pt-pt,
  zh; EN 90 cues) plus h265.en.studio.srt; script.<lang>.md
  machine-draft translations written alongside.
- chapters.md — Intro 0:00; beats at 0:10 / 1:15 / 2:31 / 4:14
  (analytic, from fitted segment durations + the 10 s intro card).
- Intro/outro cards: present in folder; being regenerated for
  Episode 54 by the renumber pass (do not use the pre-renumber
  frames for verification).

## Trim + first build — Dec 29, 2026 (owner: "Trim per the sketches, then build and stage")

- TRIM: 849 -> 660 words (beats 166/177/255/251 -> 143/137/190/190;
  sentences 8/9/12/9 -> 8/6/8/8). Beats 3+4 took the deep cuts per the
  prep sketch: beat 3's landing tour compressed to its four facts
  (broadcast/streaming, Ultra HD Blu-ray, iPhone/HEVC capture,
  HEIF/HEIC) with the framing sentences (saving/next-gen, pockets,
  second-life, closing) dropped; beat 4 kept the three pools (MPEG LA
  HEVC pool; HEVC Advance / Access Advance; Velos Media) + outside
  holders and the no-single-agreement point, with the uncertainty and
  uneven-spread closes merged into one sentence. All 25 fact-checked
  claims and hedges preserved (subjective-test hedge "for the
  sequences and settings used"; Windows HEVC extension "could").
  Translation lists in make_subtitles.py rewritten for the new
  sentence counts in FR/ES/IT/PT_BR/ZH/PA (PT_PT derives from PT_BR).
  Pre-trim backup: files/hidden_files/video-codecs-trim-backup-2026-12-29/h265/
  (MD5SUMS.txt verified).
- RE-RECORD: all four beats re-recorded whole (Rueful Umbrella),
  pushed to the Mac md5-verified.
- TIMINGS: re-run on the Mac with the SMALL model
  (make_timings.py; timings.json source field confirms small);
  fitted speech ends 56.261 / 56.435 / 77.957 / 78.391 s. No
  number-token special cases were needed.
- CARDS: regenerated (make_intro_cards.py / make_outro_cards.py) —
  title-only, v2 hue 306.0 deg (Video Codecs anchor 31.0, position 3);
  settled frame verified: no episode number.
- VISUAL FIXES (make_clips.py, per text-fix-patterns-2026-12-27.md):
  M1 hdr_gate (HDR_CLEAR=3.0) on every beat-start headline (beats 1-4,
  incl. beat 1's second plate-phase headline); M6 _fit_font
  shrink-to-fit in _chip and in beat 2's two card titles; beat 2
  audited sites fixed — left card title "H.264 — fixed macroblocks"
  (380 px in a 380 px card) shrunk to fit its card, both cards'
  diagrams shrunk inside their borders (grid cells 65->52 px,
  quadtree 260->200 px and centred) so the caption lines clear the
  border lines, intra-modes strip label moved to bottom-centre
  (640, 652) inside the strip; M5: beat 4's "No single agreement"
  line moved y 580 -> 560, clear of the y 585-640 band zone. M2: no
  successive band lines exist in this episode — nothing to end-gate.
  Clip anchors remapped for the new sentence counts (beat 2: grid
  A[0], CTU A[1], flat-sky window A[3]<=t<A[4], intra fan A[4];
  beat 3: plate phase t<A[2], cards A[2]/A[3]/A[4]/A[5], still-tests
  band A[7]; beat 4 anchors unchanged — the merged close keeps A[7]).
  HEADERS in build_umbrella.py verified == panels.TITLES (no change).
- BUILD (Mac, build lock held, ffmpeg-full first in PATH): stale
  clips/frames deleted, all four beats re-rendered, clean_all.py +
  build_all.py h265 -> SUMMARY OK, JOIN DONE. Finals (Mac out/,
  pulled back md5-verified): landscape with-intro-outro 288.133 s,
  portrait with-intro-outro 288.200 s — both <= 300 s, exactly 8
  subtitle streams each. Landscape md5 b588e3807fd1b81d5b3853e1505ce6b6.
- FRAME AUDIT on the built landscape final (beat starts at true
  fitted starts 10.0 / 66.9 / 123.8 / 202.4 in the final): local
  0.3 / 2.75 / 3.2 / 3.8 s series for every beat — pill alone in the
  top zone until 2.9 s, headlines fully legible at 3.8 s; beat-2
  collision windows incl. mid-transition frames — all three audited
  defects gone; beat-3 cards and beat-4 pools/close settled frames
  clean.
- PACKAGE: files/publishing/staging/video-codecs-section/ep98-h265/
  (landscape master, 16 subtitle files — EN studio file byte-matches
  the join-produced h265.en.studio.srt, thumbnail.png from the master
  at 6.5 s, description.txt with chapters at the true fitted starts).
  Nothing uploaded.
