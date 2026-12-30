# Ep26 — What is Additive Blending? — YouTube staging package

Refreshed Dec 23, 2026 for the RETITLE + REFOCUS (owner-approved Dec 23, 2026, 18:07 EST).
STAGING ONLY — not uploaded.

## Pre-build record (resolved Dec 23, 2026 — the rebuild has landed)

At refresh time the video file in this package was the OLD cut (364.23 s) under the OLD
title "What is Additive and Blend Modes?". François rebuilt the episode on the Mac on
Dec 23, 2026 (new final 287.47 s) and that final now sits in this package — see the
completion record at the end. The replacement upload is made from THAT final.

- Current staged upload: https://youtu.be/HqDz4ieby4U (364.23 s, old title) — stands until
  the rebuild; it will be replaced and deleted in the publishing chat's flow.
- **The replacement upload carries the NEW title: "What is Additive Blending?"**

## What changed (Dec 23, 2026 refocus)

- Retitle: "What is Additive and Blend Modes?" → "What is Additive Blending?" (slug unchanged).
- Content refocus on additive blending: the Multiply/Screen/contrast catalogue beats are cut
  (the five modes moved to the Blend Modes atlas, Ep147–151). New script 654 words; all four
  beats re-recorded (Rueful Umbrella); plain 270.43 s → expected final ≈ 287.43 s.
- New Beat 1 opening: two real float32 light fields summed per-pixel (crossing readout
  0.62 + 0.58 = 1.20, sampled from the arrays). Beat 2 commutativity panels pixel-identical.
- Claim audit before recording: all claims PASS (one star-trail stacking nuance in source.md).

## Thumbnail

- File: `thumbnail.png` — regenerated Dec 23, 2026 from the NEW intro card (frame at 6.5 s).
- Verified from the rendered frame: "Episode 26" + "What is Additive Blending?" exact
  Title Case; hue 197.7° (blue) ✓.

## Subtitles (in `subtitles/`)

Refreshed from `episodes/additive-blend-modes/subtitles/` — 8 plain SRTs + 8 studio SRTs
(translated studio files generated with the verified +10 s shift; the generated EN studio
is byte-identical to the production EN studio file):
en 79, fr 77, es 70, it 75, pt-br 70, pt-pt 71, zh 56, pa 66 cues (studio counts identical).
Beats 2–4 fully re-translated in all 7 languages; Beat 1 keeps its Dec 23 translations
except the new successor sentence (S2).

## Chapters

From the regenerated `episodes/additive-blend-modes/chapters.md` (new beat titles):
0:00 Intro · 0:10 Plus: The Operator That Adds Light · 1:51 Addition Is What Light Does ·
2:43 Where Addition Runs the World · 3:44 The Rest of the Shelf.
Description's Previous/Next lines point at the current staged uploads (Ep25
https://youtu.be/HrBtlo8aw8M, Ep27 https://youtu.be/9usgyeJHJ5o); the publishing chat
re-points the chains when the replacement uploads land.

## Tags

Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: additive blending, plus blend mode, linear dodge, superposition, porter-duff
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: series playlist until Ep27 publishes.

## Package completion — Dec 23, 2026 (evening Mac build) — READY FOR REPLACEMENT UPLOAD

- François built the retitled, refocused episode on the Mac on Dec 23, 2026 (build-log SUMMARY: OK). The package video is now that Mac final: `additive-blend-modes-episode-landscape-with-intro-outro.mp4`, verified duration **287.47 s** (ffprobe 287.467 s), 1 video + 1 audio + **8 subtitle streams** (ffprobe-verified in this pass).
- Chapters in `description.txt` verified against the current production `episodes/additive-blend-modes/chapters.md` (0:10 / 1:51 / 2:43 / 3:44, new beat titles) ✓. EN subtitles in `subtitles/` verified against production: **79 cues** ✓.
- Title check: `description.txt`, these notes and `thumbnail.png` all carry the NEW title **"What is Additive Blending?"** — the thumbnail was verified from the rendered card itself ("Episode 26" + "What is Additive Blending?", blue card) in this pass ✓. Ep27's `description.txt` Previous line was also corrected to the new title in this pass.
- The earlier "pending rebuild / do not upload" note in this file is historical and resolved by this build. **This package is READY FOR REPLACEMENT UPLOAD** — the replacement upload carries the NEW title "What is Additive Blending?" (unlisted replacement in the publishing chat's flow; the staged upload https://youtu.be/HqDz4ieby4U still carries the old-title cut; nothing public).

## Package refresh — Dec 24, 2026 (OIT insert card fix) — READY FOR REPLACEMENT UPLOAD

- Owner ruling (Dec 24, 2026, 13:37 EST) inserted What is Order-Independent Transparency? as the new Ep26 in Alpha Compositing — **this episode is now Ep27** (folder name unchanged). The card-fix rebuild (VM, Dec 24, 2026) carries the regenerated intro card for the new number. Narration, timings, subtitles and chapters are unchanged — only the intro/outro cards changed.
- Package video replaced with the rebuilt final: `additive-blend-modes-episode-landscape-with-intro-outro.mp4`, 13,055,968 B, verified duration **287.47 s** (ffprobe 287.467 s — identical length to the superseded cut), 1 video + 1 audio + **8 subtitle streams**, full decode clean; package copy byte-identical (md5) to the project `files/out/` final.
- Thumbnail regenerated from the new final (frame at 6.5 s) and verified from the rendered frame: reads **"Episode 27"** + "What is Additive Blending?" on the new-position hue (red family) — the old package thumbnail read "Episode 26" on the old blue card.
- Description updated per `doc-review/oit-insert-xref-audit-2026-12-24.md` §3: self-number 26 → **27**; Next line now "Episode 28 — What is Linear vs Gamma Blending?". Chapters unchanged (0:10 / 1:51 / 2:43 / 3:44).
- CHAIN NOTE: the chain LINKS point at the CURRENT staged uploads and the publishing chat re-points them to the new IDs after the replacement pass — Next → Ep28's current upload https://youtu.be/bXv24zov0vg (re-point to Ep28's NEW upload ID after its replacement); Previous → Ep25's current upload https://youtu.be/HMTu1a-2Cdo (Ep25 is not being replaced in this pass; the package's Previous link was refreshed from the deleted HrBtlo8aw8M to the live upload in this pass so the package carries the current chain). Under the new order this episode's previous episode is Order-Independent Transparency (Ep26) — the Previous line is re-pointed to OIT when OIT is produced and staged (audit §3).
- Subtitles unchanged and verified: every file present in production `episodes/additive-blend-modes/subtitles/` is byte-identical in this package (EN **79 cues** ✓); the 7 translated studio SRTs exist only in the package (generated +10 s shift; spot-checked first cue 00:00:10,000), as before. Left as-is.
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/TpTrwKTiNTs still carries the pre-insert "Episode 26" card until the publishing chat runs the replacement; nothing public.
