# Ep26 — What is Order-Independent Transparency? — YouTube staging package

Produced Dec 24, 2026 on the owner's same-day commission (he looked for the episode on YouTube and asked for it there). First staged upload Dec 24, 2026 evening: https://youtu.be/nplRfuZwlaQ. **READY FOR REPLACEMENT UPLOAD** (Dec 24, 2026, 23:21 EST refresh) — the package video now carries the beat-1 flicker fix approved by the owner; the live staged upload `nplRfuZwlaQ` still carries the pre-fix cut until the publishing chat runs the replacement pass.

## Final video
- File: `order-independent-transparency-episode-landscape-with-intro-outro.mp4` — the VM-built final from `episodes/order-independent-transparency/out/` (byte-identical copy, cmp-verified).
- Verified duration: **248.63 s** (4:09) — under the 5:00 ceiling ✓
- Streams: 1 video (h264) + 1 audio (aac) + **8 subtitle streams** (eng, spa, fra, ita, pan, por, por, zho) ✓, full decode clean, join self-checks OK.
- Portrait final (248.70 s, 8 subtitle streams) stays in the episode folder's `out/` for the feed platforms.

## Thumbnail
- File: `thumbnail.png` — settled portrait intro-card frame at 6.5 s.
- Verified from the rendered frame itself: card reads **"What is Order-Independent Transparency?"** (title only, no episode number — the portrait rule) ✓. The landscape card carries "Episode 26" (verified in the final at 6.5 s).
- Card hue: Ep26 golden-angle hue = ((26−1) × 137.508) mod 360 = **197.7°** (azure).

## Subtitles (in `subtitles/`)
16 files: the 8 plain SRTs copied byte-identical from `episodes/order-independent-transparency/subtitles/` plus all 8 studio SRTs regenerated with the +10 s shift (generated EN studio is byte-identical to the production `order-independent-transparency.en.studio.srt`).
- Cue counts: en 70, fr 64, es 62, it 62, pt-br 61, pt-pt 60, zh 47, pa 55.
- Content check: first cue at the episode opening in every language; beat-1 text matches `script.md` / `script.<lang>.md` in all 8 (pt-BR/pt-PT distinct) ✓.
- Terminology note: "revealage" is McGuire & Bavoil's own coinage and is kept untranslated in every language (the section's OpenEXR precedent) — see the episode manifest.

## Chapters
From `episodes/order-independent-transparency/chapters.md`, verified against the built segment durations (53.77 / 56.18 / 65.65 / 56.22 s): 0:10 / 1:03 / 1:59 / 3:05 ✓.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: order-independent transparency, weighted blended oit, depth peeling, per-pixel linked lists, revealage, alpha compositing, transparency sorting
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: Ep27 (next episode).

## Beat-1 flicker fix — package refresh Dec 24, 2026 (23:21 EST)
- Owner flagged flicker in beat 1's ABC probe letters on the staged cut and approved the fixed portrait preview Dec 24, 2026, 23:21 EST ("it's all looking pretty good").
- Cause/fix (production, `make_clips.py` only): the probes were re-picked per frame near the panes' z = 4.89 depth tie, so the letter stacks jittered position. Probes are now fixed per window — each chosen pixel's true order holds on every frame of its window (0 order violations: 0/155 and 0/289 frames) — and the letter stacks are drawn last, on top of panes, particles, crosshairs, arcs and callouts, anchored clear of the centre dots and callout text.
- Verification: episode rebuilt on the VM (SUMMARY OK); frame-diff on the shipped landscape final shows 0 px letter movement within each state (one stack 1 px AA-edge noise); durations and cue counts identical to the pre-fix build — landscape-with-intro-outro **248.63 s**, portrait **248.70 s**, 8 subtitle streams each.
- This refresh: package video replaced with the rebuilt final — cmp-verified byte-identical to `episodes/order-independent-transparency/out/order-independent-transparency-episode-landscape-with-intro-outro.mp4` (18,430,876 B, md5 74f04393…), duration 248.63 s, 8 subtitle streams, decode spot-checks clean (20 s / 120 s / 240 s).
- Unchanged by the fix and re-verified in this refresh, left as they were: all 16 subtitle files (plain SRTs byte-identical to production; EN studio byte-identical to production studio; EN **70 cues**), `description.txt` (chapters 0:10 / 1:03 / 1:59 / 3:05; Previous → Ep25 `HMTu1a-2Cdo`, Next → Ep27 `glX6x5gFUmE`), `thumbnail.png`, and chapters (production `chapters.md` matches the description).

## Chain actions for the staging upload (publishing chat)
- Insert into the Alpha Compositing playlist `PLEmdnl-yWLnk` between Ep25 and Ep27 (position 5 of 6 → the playlist becomes exactly seven in order: 22, 23, 24, 25, 26, 27, 28).
- Re-point Ep25's Next (description + end screen) from Ep27 `glX6x5gFUmE` to this upload, and Ep27's Previous (description) from Ep25 `HMTu1a-2Cdo` to this upload — this package's own description already carries the current Previous/Next pair.
- End screen on this upload: Next episode (Ep27).
