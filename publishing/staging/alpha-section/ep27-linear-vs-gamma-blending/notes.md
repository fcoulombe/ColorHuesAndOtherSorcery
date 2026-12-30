# Ep27 — What is Linear vs Gamma Blending? — YouTube staging package

Staged Dec 22, 2026. STAGING ONLY — not uploaded.

## Final video
- File: `linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4` (copied from the Mac final in `/Users/fcoulombe/src/ColorScienceBook/out/`)
- Verified duration: 370.70 s (ffprobe 370.700 s; expected Mac duration 370.70 s) ✓
- Streams: 1 video (h264) + 1 audio (aac) + **8 subtitle streams** ✓

## Thumbnail
- File: `thumbnail.png` — settled intro-card frame extracted from the fetched final at 6.5 s (the 2.5 s frame is the series sting only, no episode number/title).
- Verified from the rendered frame itself: card reads **"Episode 27"** and **"What is Linear vs Gamma Blending?"** — exact Title Case title from `build-tools/sections.json` ✓.
- Card hue: Ep27 golden-angle hue = ((27−1) × 137.508) mod 360 ≈ 335.2°. Accent rule sampled at **5.5°** (red) ≈ series base orange (~27°) + 335.2° rotation, wrapping past 360° ✓ — golden-angle progression completes the section (orange → teal → magenta → green → blue → red).

## Subtitles (in `subtitles/`)
Copied from `episodes/linear-vs-gamma-blending/subtitles/` — 9 files:
- `linear-vs-gamma-blending.en.srt` (104 cues), `linear-vs-gamma-blending.en.studio.srt` (104 cues, +10 s studio shift)
- `linear-vs-gamma-blending.es.srt` (93), `linear-vs-gamma-blending.fr.srt` (99), `linear-vs-gamma-blending.it.srt` (94), `linear-vs-gamma-blending.pa.srt` (79), `linear-vs-gamma-blending.pt-br.srt` (92), `linear-vs-gamma-blending.pt-pt.srt` (90), `linear-vs-gamma-blending.zh.srt` (69)

Content check (all files): first cue starts at 0.00 s (plain) / 10.00 s (studio) ✓; first-beat text matches `script.md` / `script.<lang>.md` beat 1 in every language ✓ (zh prefix match; pa verified by direct text comparison); cues cover all 4 beats (boundaries 0 / 85.1 / 167.0 / 261.4 s plain time) and run to 353.3 s of the 354.0 s plain cut ✓.

## Chapters
From `episodes/linear-vs-gamma-blending/chapters.md`, verified against precise beat starts (10 s intro + clip durations 85.133 / 81.833 / 94.467 / 92.567 s → 0:10 / 1:35 / 2:56 / 4:31; beat 3 starts at 176.97 s = 2:56.97) ✓.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: gamma correction, linear workflow, srgb, gamma blending, linear color space
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: series playlist (Ep27 closes the Alpha Compositing section; next episode is Ep28 OpenColorIO).

## Package refresh — Dec 23, 2026 (four-beat visual rework)
- Video replaced with the rebuilt Mac final carrying the Dec 23 visual rework (all four beats: real-math spotlight composite in beat 1 replacing the hardcoded overlap value, physical patches in beat 2, real-`over` sprite coverage sweep in beat 3, pipeline-journey beat 4 — narration, timings, subtitles and durations untouched): `linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4`, 18,165,254 B, verified duration **370.70 s** (identical to the superseded cut), 1 video (h264) + 1 audio (aac) + **8 subtitle streams**, full decode clean.
- Subtitles: narration unchanged, so no content refresh was needed — all 8 studio SRTs were regenerated from the episode folder's current plain SRTs with the verified +10 s shift and every one came out **byte-identical** to the studio files already in this package (kept as-is); the regenerated EN studio is also byte-identical to the production `linear-vs-gamma-blending.en.studio.srt`, the same sanity anchor as the ep23–26 refreshes. The package's plain SRTs were likewise verified byte-identical to the episode folder's for all 8 languages.
- Thumbnail and description unchanged (chapters unchanged). Package is ready for the publishing chat's re-upload; the current staged upload (youtu.be/YNpOQxBwP1g) still carries the pre-rework cut.

## Notes / anomalies
- Only the EN studio SRT exists in the production subtitles folder; translated studio SRTs were NOT present (same as Ep22–26). Plain SRTs for all 8 languages + EN studio staged as produced; translated studio files can be generated from the plain SRTs with the +10 s shift.
- Description's Previous line names Ep26 with its URL left as "[pending staging upload]" for the publishing chat to fill. No Next line (added when Ep28's URL exists).

## Package refresh — Dec 23, 2026 (beat-4 line fix)
- One narration sentence changed in beat 4 (owner-approved Dec 23, 2026, 17:20 EST; the old wording described the pre-restructure Ep22): "Six episodes ago, alpha was a spare channel in a file." -> "Six episodes ago, alpha was just the number that blends." Beat 4 re-recorded whole (Rueful Umbrella), timings re-derived (faster-whisper small; fitted speech_end 92.065 -> 94.109 s), beat-4 clip re-rendered against the new take (chip onsets over 12.848 / in 13.565 / atop 14.196 / xor 14.913 / plus 15.717 fitted — frame-verified), all subtitle tracks regenerated.
- Subtitles in this package refreshed from production: the 9 production files (8 plain + EN studio) copied over; the 7 translated studio SRTs regenerated from the new plain SRTs with the verified +10 s shift (method anchor: regenerated EN studio is byte-identical to the production `linear-vs-gamma-blending.en.studio.srt`). Cue counts unchanged (en 104, fr 99, es 93, it 94, pt-br 92, pt-pt 90, zh 69, pa 79); the new sentence appears exactly once in every track, the old sentence nowhere. Beat starts unchanged (0:10 / 1:35 / 2:56 / 4:31 with intro); new plain total 355.85 s.
- Video NOT replaced: this package still holds the 370.70 s final, and the current staged upload (youtu.be/9usgyeJHJ5o) stands, until François's Mac rebuild produces the new final (expected landscape-with-intro-outro **372.85 s**) and the publishing chat runs the replacement upload. Thumbnail and description unchanged (chapters unchanged).

## Package refresh — Dec 23, 2026 (SECOND REWORK — beats 1–2 + closing line) — rebuild completed Dec 23, 2026

- At refresh time the video in this package was still the 372.85 s line-fix cut. François's Mac rebuild of `linear-vs-gamma-blending` landed Dec 23, 2026 and the second rework's new final (**400.53 s**) now sits in this package — see the completion record at the end. The current staged upload (youtu.be/9usgyeJHJ5o) stands until the replacement upload.
- What changed (owner-approved Dec 23, 2026, 18:22 EST; proposal `files/doc-review/ep27-blending-and-squint-proposal-2026-12-23.md`): Beat 1's demo is now the compositing act itself (two translucent panes over a detailed backdrop, encoded pass then linear replay, split hold; visuals only, clip identical 85.133 s; seam measured from the arrays — code 100 encoded vs 126 linear at the surveyed rim pixel, 98.5 vs 124.9 on rendered frames). Beat 2 re-recorded whole with the inserted checkerboard passage verbatim (the board is half the light by construction; the melt is a blur computed on the light, measuring code 186.0 on the rendered frame); new beat-2 segment 110.016 s. Beat 4 re-recorded whole for the closing line only — final confirmed wording (owner, Dec 23, 2026, 18:36 EST, after the Color in Software restructure moved OpenColorIO to the section finale): "What runs this pipeline for a living is where the series goes next: Color in Software — the color-managed tools of the trade, beginning with the working color space." (An OpenColorIO-worded variant was recorded once and superseded the same evening; it is in no delivered file.) Porter-Duff chip onsets re-fitted (over 12.000 / in 12.761 / atop 13.239 / xor 13.957 / plus 14.370). Beat 3 untouched.
- Subtitles in this package refreshed from production: the 9 production files copied over; the 7 translated studio SRTs regenerated from the new plain SRTs with the verified +10 s shift (method anchor: regenerated EN studio byte-identical to production). Cue counts: en 112, fr 109, es 102, it 102, pt-br 101, pt-pt 99, zh 75, pa 87 (studio 112). The inserted passage and the new closing line appear exactly once in every track; OpenColorIO and the old "next story" line appear nowhere.
- Chapters updated in description.txt: 0:10 / 1:35 / **3:25** / **4:59** (beat 2 grew ≈ +28 s). New plain total 383.50 s. Thumbnail unchanged (card unchanged).

## Package completion — Dec 23, 2026 (evening Mac build) — READY FOR REPLACEMENT UPLOAD

- François built the reworked episode on the Mac on Dec 23, 2026 (build-log SUMMARY: OK). The package video is now that Mac final: `linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4`, verified duration **400.53 s** (ffprobe 400.533 s), 1 video + 1 audio + **8 subtitle streams** (ffprobe-verified in this pass).
- Chapters in `description.txt` verified against the current production `episodes/linear-vs-gamma-blending/chapters.md` (**0:10 / 1:35 / 3:25 / 4:59**) ✓. EN subtitles in `subtitles/` verified against production: **112 cues** ✓.
- The earlier "pending rebuild / do not upload" notes in this file are historical and resolved by this build. **This package is READY FOR REPLACEMENT UPLOAD** (unlisted replacement in the publishing chat's flow; the staged upload https://youtu.be/9usgyeJHJ5o still carries the previous cut; nothing public).

## Package refresh — Dec 24, 2026 (length trim) — READY FOR REPLACEMENT UPLOAD

- Owner decision (Dec 24, 2026, publishing chat): trim to under 5:00 before anything publishes. Plan approved as proposed: 873 → 631 words target; production landed at 636, then the plan's pre-named fallback cut was applied (beat 2's closing question sentence, −15 words → **621 words**) because the trimmed plain cut plus the +17 s intro/outro delta landed at ≈5:00 — not under the ceiling. All four beats re-recorded whole (Rueful Umbrella; beat 2 re-recorded again for the fallback). The checkerboard/squint/melt sequence survives step for step and the closing line is verbatim ("…beginning with the working color space."). Cuts per `doc-review/alpha-trim-proposals-2026-12-24.md`.
- Subtitle content audit (Dec 24, 2026) found Ep27's beat-1 translation tables stale in ALL 7 languages (kept "Compositing is nothing but arithmetic…" sentence untranslated; a cut fringe sentence still present) — fixed in production and subtitles regenerated. The package SRTs are the post-audit production files (byte-identical copies).
- François built the trimmed episode on the Mac on Dec 24, 2026 (build-log-4.txt SUMMARY: all OK). The package video is now that Mac final: `linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4`, 16,296,723 B, verified duration **293.30 s** (ffprobe 293.300 s), 1 video + 1 audio + **8 subtitle streams**, full decode clean.
- Subtitles refreshed from production: plain SRTs copied byte-identical (cue counts: en 80, es 84, fr 87, it 83, pa 73, pt-br 82, pt-pt 81, zh 64); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio byte-identical to the production `linear-vs-gamma-blending.en.studio.srt`). Spot-check: the audit-fixed arithmetic sentence is present in the EN and FR package SRTs; the cut fringe sentence is absent.
- Description regenerated from the current `episodes/linear-vs-gamma-blending/chapters.md` (0:10 / 0:56 / 2:19 / 3:41). Previous line now carries Ep26's current staged upload (https://youtu.be/TpTrwKTiNTs) — Ep26 is NOT being replaced, so this chain line stays valid after the replacement pass.
- Thumbnail unchanged (episode number/title card unchanged).
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/djf89TRBxic still carries the 400.53 s Dec 23 evening cut until the publishing chat runs the replacement; nothing public.

## Package refresh — Dec 24, 2026 (OIT insert card fix) — READY FOR REPLACEMENT UPLOAD

- Owner ruling (Dec 24, 2026, 13:37 EST) inserted What is Order-Independent Transparency? as the new Ep26 in Alpha Compositing — **this episode is now Ep28** (folder name unchanged). The card-fix rebuild (VM, Dec 24, 2026) carries the regenerated intro card for the new number. Narration, timings, subtitles and chapters are unchanged — only the intro/outro cards changed.
- Package video replaced with the rebuilt final: `linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4`, 16,276,667 B, verified duration **293.30 s** (ffprobe 293.300 s — identical length to the trimmed cut it supersedes), 1 video + 1 audio + **8 subtitle streams**, full decode clean; package copy byte-identical (md5) to the project `files/out/` final.
- Thumbnail regenerated from the new final (frame at 6.5 s) and verified from the rendered frame: reads **"Episode 28"** + "What is Linear vs Gamma Blending?" on the new-position hue (green family) — the old package thumbnail read "Episode 27" on the old red card.
- Description updated per `doc-review/oit-insert-xref-audit-2026-12-24.md` §3: self-number 27 → **28**; Previous line now "Episode 27 — What is Additive Blending?". Chapters unchanged (0:10 / 0:56 / 2:19 / 3:41).
- CHAIN NOTE: the Previous LINK still points at Ep27's current staged upload https://youtu.be/TpTrwKTiNTs — the publishing chat re-points it to Ep27's NEW upload ID after the replacement pass. No Next line (unchanged; the following episode has no staged upload).
- Subtitles unchanged and verified: every file present in production `episodes/linear-vs-gamma-blending/subtitles/` is byte-identical in this package (EN **80 cues** ✓ — the post-audit production files); the 7 translated studio SRTs exist only in the package (generated +10 s shift; spot-checked first cue 00:00:10,000), as before. Left as-is.
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/bXv24zov0vg still carries the pre-insert "Episode 27" card until the publishing chat runs the replacement; nothing public.

## Card-match fix — Dec 27, 2026 (owner-ordered Alpha card verification)
The Dec 27 Ep25/26 swap was records-only, so this episode's published cut carried the card pair keyed to its OLD position 25 (measured intro/outro hue 88.6/88.6, Δ 0.0 — internally matched but one golden-angle slot off). Cards regenerated keyed to the CURRENT position 26 (nominal hue 197.7; measured 223.1/223.1, Δ 0.0, artwork offset +25.4 — in the healthy band), re-joined on the Mac (build-log-cardmatch-alpha-linear-vs-gamma-blending.txt, SUMMARY OK). Package master replaced with the rebuilt final (md5 80a386d09409914fd3d39f72d647be67, byte-identical to the Mac master), duration 293.300 s (canonical 293.30), 8 subtitle streams, thumbnail re-extracted at 6.5 s. Pre-fix final + old cards backed up at files/hidden_files/cardmatch-alpha-backup-2026-12-27/linear-vs-gamma-blending/. READY FOR REPUBLISH (replacement upload) — the live Ep26 upload tAckUpGU2Jk still carries the old-hue cards.
