# Episode 52 — Video Codec Fundamentals — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. The owner's Mac mega build runs build_all.py, which consumes
exactly the inputs verified below; no finals are built on the VM
(prep-only mode, Dec 21, 2026).

Displayed as **Episode 52** (Video Codecs section, Episodes 52–57;
renumbered from 77 in the COLOR-FIRST order, Dec 21, 2026 — the
renumber pass regenerates the intro/outro cards; card hue follows the
DISPLAY number: hue(52) = 172.9°, golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 22, 2026): PREP COMPLETE, render-ready. Everything the
Mac build needs is in this folder and verified as listed below;
`out/` is intentionally absent.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(files/doc-review/ep77-video-codec-fundamentals-script-draft-2026-12-20.md;
the draft's number is pre-renumbering), used VERBATIM — panels.py NARR
diffed against script.md on Dec 21, 2026: all four beats match exactly
(769 words; 4 beats: 1 Not Just Moving Stills · 2 Three Kinds of
Frame · 3 Guess the Motion, Send the Difference · 4 Groups of
Pictures and the Price of Prediction; 12/10/13/9 sentences). No
spoken episode numbers; no placement references invalidated by the
renumber. Factual anchors and withheld claims are in source.md and
the draft's Draft facts (the unsourced P/B size ratios are NOT spoken
or printed).

## Verified inputs
- Narration takes audio-umbrella/beat1–4.mp3 (Rueful Umbrella),
  raw takes −23.3…−21.7 LUFS integrated, TP −1.1…−1.0 dBTP;
  build_umbrella's measured loudnorm chain targets −16 LUFS /
  −1.5 dBTP at build time.
- timings.json — ASR word onsets (faster-whisper; the "base" model
  was substituted under VM memory pressure on Dec 21, 2026 after the
  "small" model was OOM-killed twice; the source field in
  timings.json records this. Beat 1's base-model speech_end matched
  the small model's exactly, 78.348 s.)
- clips/beat1–4.mp4 — 1280×720 animated clips rendered at full
  segment length: 79.07 / 84.27 / 87.50 / 84.63 s (ffprobe-verified,
  moov intact). Portrait segments are derived by build_umbrella from
  the landscape segments (this fork's design; no separate portrait
  clips exist, as in the produced rgbm/bc6h folders).
- subtitles/ — 8 language SRTs (en, es, fr, it, pa, pt-br, pt-pt,
  zh; EN 99 cues) plus video-codec-fundamentals.en.studio.srt;
  script.<lang>.md machine-draft translations written alongside.
- chapters.md — Intro 0:00; beats at 0:10 / 1:29 / 2:53 / 4:21
  (analytic, from fitted segment durations + the 10 s intro card).
- Intro/outro cards: present in folder; being regenerated for
  Episode 52 by the renumber pass (do not use the pre-renumber
  frames for verification).

## TRIM + FIRST BUILD (Dec 29, 2026 — owner pattern ruling "Trim per the sketches, then build and stage")

- Narration trimmed 769 → 641 words (beats 187/189/200/193 → 158/156/164/163;
  sentences 12/10/13/9 → 12/10/12/9 — beat 3's "Then comes the honest part."
  deleted, all other trims in-sentence; seek and error-propagation points now
  land once each). All 21 fact-check claims preserved with hedges; beat 4's
  "organised" spelling LEFT AS-IS per owner's call (noted, not fixed).
  panels.py NARR and script.md match exactly; make_subtitles.py translation
  lists updated for every changed beat (FR/ES/IT/PT_BR/ZH/PA; PT_PT derives
  from PT_BR) — per-beat sentence counts match EN in all 8 languages.
  Pre-trim backup: files/hidden_files/video-codecs-trim-backup-2026-12-29/
  video-codec-fundamentals/ (MD5SUMS.txt verified).
- All 4 beats re-recorded whole (Rueful Umbrella). Timings re-run on the Mac
  with the SMALL model (timings.json source: "make_timings.py (faster-whisper
  small, word timestamps)"), pulled back md5-verified.
- Cards regenerated: title-only, v2 hue (Video Codecs anchor 31.0°, position 1,
  nominal 31.0°) — settled frame verified, no episode number.
- Visual fixes in make_clips.py (text-fix-patterns M1–M6): HDR_CLEAR=3.0
  hdr_gate on all four beat-start headlines (M1); beat-3 "Motion estimation"/
  "Motion compensation" chips moved off the headline into the empty middle
  column (455,186,825,274)/(455,364,825,452) with the "Motion vector" label
  moved y282→296 (M3); residual panel end-gated at the closing band line so
  the band owns y 585–640 alone (M5); _chip and _frame_card shrink-to-fit
  (M6). Beat-3 sentence anchors remapped for the deleted sentence
  (A[7]→A[6], A[8]→A[7], A[9]→A[8], A[11]→A[10]). build_umbrella HEADERS ==
  panels TITLES verified in place. Frame audit on the built master (every
  beat start at local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s + beat-3 collision
  windows): both register defects gone, headlines fully legible at 3.8 s.
- FIRST BUILD on the Mac (build log ~/build-log-vc-vcf.txt, JOIN DONE /
  SUMMARY OK): landscape with-intro-outro 294.800 s, portrait
  with-intro-outro 294.833 s — both ≤ 300 s, exactly 8 subtitle streams each.
  Landscape master md5 3846c679b4548221b9afc46bdfc333d5.
- Staging package: files/publishing/staging/video-codecs-section/
  ep96-video-codec-fundamentals/ (master, 16 subtitle files — EN studio
  byte-matches the join-produced en.studio.srt, thumbnail.png, description.txt
  with chapters at fitted starts 0:10/1:16/2:24/3:39). NOT uploaded.
