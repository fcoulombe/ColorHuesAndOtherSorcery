# Episode 53 — H.264 — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`. The owner's Mac mega build runs build_all.py, which consumes
exactly the inputs verified below; no finals are built on the VM
(prep-only mode, Dec 21, 2026).

Displayed as **Episode 53** (Video Codecs section, Episodes 52–57;
renumbered from 78 in the COLOR-FIRST order, Dec 21, 2026 — the
renumber pass regenerates the intro/outro cards; card hue follows the
DISPLAY number: hue(53) = 310.4°, golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 22, 2026): PREP COMPLETE, render-ready. Everything the
Mac build needs is in this folder and verified as listed below;
`out/` is intentionally absent.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM — panels.py NARR diffed against script.md on Dec 21, 2026:
all four beats match exactly (778 words; 4 beats: 1 One Standard,
Two Names · 2 Sharper Predictions Everywhere · 3 Two Entropy
Coders, a Menu of Profiles · 4 Half the Bits, and Everywhere;
10/12/13/12 sentences). No spoken episode numbers. The one relative
reference — beat 1's recap of the fundamentals ("guess the picture,
send the difference, pack the result") — still points at Episode 52,
which immediately precedes it in the COLOR-FIRST order, so the
renumber invalidates nothing and no re-recording is needed.
Tooling note: make_timings.py's number expansion gained a thousands
branch on Dec 22, 2026 (figures like this episode's 14,496
macroblocks crashed the aligner); VM-side tooling only, no show
content affected.

## Verified inputs
- Narration takes audio-umbrella/beat1–4.mp3 (Rueful Umbrella),
  raw takes −22.59 / −22.04 / −21.89 / −22.45 LUFS integrated,
  TP −0.76…−2.09 dBTP; build_umbrella's measured loudnorm chain
  targets −16 LUFS / −1.5 dBTP at build time.
- timings.json — ASR word onsets (faster-whisper; the "base" model
  was substituted under VM memory pressure on Dec 21, 2026 after the
  "small" model was OOM-killed twice; the source field in
  timings.json records this).
- clips/beat1–4.mp4 — 1280×720 animated clips rendered at full
  segment length: 81.93 / 84.63 / 88.03 / 76.00 s (ffprobe-verified,
  moov intact). Portrait segments are derived by build_umbrella from
  the landscape segments (this fork's design; no separate portrait
  clips exist, as in the produced rgbm/bc6h folders).
- subtitles/ — 8 language SRTs (en, es, fr, it, pa, pt-br, pt-pt,
  zh; EN 91 cues) plus h264.en.studio.srt; script.<lang>.md
  machine-draft translations written alongside.
- chapters.md — Intro 0:00; beats at 0:10 / 1:32 / 2:56 / 4:24
  (analytic, from fitted segment durations + the 10 s intro card).
- Intro/outro cards: present in folder; being regenerated for
  Episode 53 by the renumber pass (do not use the pre-renumber
  frames for verification).

## TRIM + FIRST BUILD (Dec 29–30, 2026 — Episode 97 in the 172 order)

Owner authority: Dec 29, 2026 pattern ruling "Trim per the
sketches, then build and stage" for unbuilt sections + standing
"keep going" order. Pre-trim sources backed up with MD5 manifest
at `files/hidden_files/video-codecs-trim-backup-2026-12-29/h264/`
(verified).

- **Trim: 778 → 657 words** (beats 200/147/196/114; sentences
  10/9/8/6 unchanged, so every clip anchor in make_clips.py kept
  its sentence). Beat 2: the three-tool tour's worked examples
  compressed to one per tool (motion's slow-pan block kept;
  intra's rebuilt above/left pixels kept; inter's pre-occlusion
  frame kept). Beat 4: adoption recap tightened to the Blu-ray /
  broadcast-HDTV / universal-language points. All 22 fact-check
  claims and hedges preserved ("the joint team's own reports
  claim savings of fifty percent or more"; "as of December 2026
  it remains the closest thing video has to a universal
  language" kept as characterization). Beats 1 and 3 untouched.
  Translations (FR/ES/IT/PT_BR/ZH/PA; PT_PT derives) rewritten
  for beats 2 and 4, per-beat sentence counts matching EN.
- **Re-recorded whole beats 2 and 4** (Rueful Umbrella, no
  splices): raw takes 58.08 s / 42.52 s (were 77.60 / 69.84).
- **Timings regenerated on the Mac with the SMALL model**
  (`timings.json` source: "faster-whisper small, word
  timestamps"; sentence counts 10/9/8/6 verified), pulled back
  md5-verified (780fd66c…).
- **Cards regenerated** (make_intro_cards / make_outro_cards):
  title-only, no episode number, v2 hue 168.5° (Video Codecs
  anchor 31.0°, position 2) — settled card frame viewed and
  verified.
- **Visual fixes in make_clips.py** (text-fix-patterns M1–M6;
  image is RGBA with alpha-composited text, so alpha gates
  render — no hard gates needed): M1 hdr_gate (HDR_CLEAR=3.0)
  on all four beat-start headlines + beat 4's second headline;
  M6 shrink-to-fit in _chip and at every fixed-box draw site.
  Beat 2: all three card captions shrink-to-fit (336 px) — they
  no longer overlap each other; Motion diagram shrunk
  (S 270→168, bottom 520→414) inside its card; Intra diagram
  moved down/shrunk (by 300→322, s 100→84) so it no longer
  covers its card title; Inter target rect lifted clear of its
  caption. Beat 3: both packer cards' name and sub-lines
  shrink-to-fit (476 px); CAVLC bar rows compressed upward
  (274 + i*19, h 11) after the frame audit caught the fourth
  bar striking through the sub-line. Beat 4: the savings label
  moved off the bar line to below the bars at full size (was
  running off the right frame edge); the four adoption chip
  labels shrink-to-fit (220 px). M2: no change needed — each
  beat carries a single band line with no successor. HEADERS
  in build_umbrella.py verified == panels.TITLES (no change).
  Beat 2's closing band line reworded to match the trimmed
  narration ("Together, they shrink the residual first").
- **Build (Mac, under the build lock):** stale clips +
  frames_anim deleted for all four beats (narration or visuals
  changed in each), re-rendered on the Mac with a driver
  repointing FB/FR to ~/Library/Fonts DejaVu; then
  `clean_all.py h264` + `build_all.py h264` (ffmpeg-full first
  in PATH), log ~/build-log-vc-h264.txt: SUMMARY OK, JOIN DONE.
  A first pass was rebuilt once more after the frame audit
  caught the CAVLC bar strike-through (beat 3 re-rendered,
  full rebuild, JOIN DONE again).
- **Finals (Mac out/, pulled back md5-verified):** landscape
  with-intro-outro **296.400 s**, portrait **296.433 s**, each
  with exactly **8 subtitle streams** — both under the 5:00
  gate. Landscape md5 59b648d6f1e6b086b0b90f80dc00609f.
- **Frame audit** on the built landscape final: beat-start
  series (local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s) for all four
  beats + every audited collision window incl. mid-transition
  frames — pill alone in the top zone until 2.9 s, headlines
  fully legible at 3.8 s, all five audited Ep97 defects gone,
  plus the CAVLC bar fix verified in a settled frame.
- **Package:** `files/publishing/staging/video-codecs-section/
  ep97-h264/` — landscape master (md5-verified against the
  Mac), 16 subtitle files (8 plain + 8 studio at +10.000 s;
  the EN studio file byte-matches the build's own
  h264.en.studio.srt, which itself byte-matches the plain
  file shifted +10.000 s), thumbnail.png (intro-card frame at
  6.5 s from the master, title-only v2), description.txt
  (Episode 97, chapters at true fitted starts 0:10 / 1:32 /
  2:35 / 4:03, Previous Ep96 / Next Ep98 on the master
  playlist placeholder). NOT uploaded — packaging only.
- Lock note: during this build the shared Mac build lock was
  found orphaned (mtime 00:57, no owning process; the AV1
  crew's timings shell had acquired it at 00:57 and exited
  without rmdir after starting its nohup timings, which
  completed). Removed the stale lock only after verifying all
  sibling builds were finished (their logs show LOCK RELEASED
  / SUMMARY OK) and no build processes remained.
