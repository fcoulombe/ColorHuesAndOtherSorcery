# Ep25 — What is Premultiplied Alpha? — YouTube staging package

Staged Dec 22, 2026. STAGING ONLY — not uploaded.

## Final video
- File: `premultiplied-alpha-episode-landscape-with-intro-outro.mp4` (copied from the Mac final in `/Users/fcoulombe/src/ColorScienceBook/out/`)
- Verified duration: 367.60 s (ffprobe 367.600 s; expected Mac duration 367.60 s) ✓
- Streams: 1 video (h264) + 1 audio (aac) + **8 subtitle streams** ✓

## Thumbnail
- File: `thumbnail.png` — settled intro-card frame extracted from the fetched final at 6.5 s (the 2.5 s frame is the series sting only, no episode number/title).
- Verified from the rendered frame itself: card reads **"Episode 25"** and **"What is Premultiplied Alpha?"** — exact Title Case title from `build-tools/sections.json` ✓.
- Card hue: Ep25 golden-angle hue = ((25−1) × 137.508) mod 360 ≈ 60.2°. Accent rule sampled at **92.6°** (yellow-green) ≈ series base orange (~27–35°) + 60.2° rotation ✓ — golden-angle progression continues.

## Subtitles (in `subtitles/`)
Copied from `episodes/premultiplied-alpha/subtitles/` — 9 files:
- `premultiplied-alpha.en.srt` (104 cues), `premultiplied-alpha.en.studio.srt` (104 cues, +10 s studio shift)
- `premultiplied-alpha.es.srt` (90), `premultiplied-alpha.fr.srt` (95), `premultiplied-alpha.it.srt` (93), `premultiplied-alpha.pa.srt` (84), `premultiplied-alpha.pt-br.srt` (90), `premultiplied-alpha.pt-pt.srt` (90), `premultiplied-alpha.zh.srt` (71)

Content check (all files): first cue starts at 0.00 s (plain) / 10.00 s (studio) ✓; first-beat text matches `script.md` / `script.<lang>.md` beat 1 in every language ✓ (zh prefix match; pa verified by direct text comparison); cues cover all 4 beats (boundaries 0 / 94.6 / 177.8 / 264.0 s plain time) and run to 350.1 s of the 350.9 s plain cut ✓.

## Chapters
From `episodes/premultiplied-alpha/chapters.md`, verified against precise beat starts (10 s intro + clip durations 94.566 / 83.233 / 86.166 / 86.900 s → 0:10 / 1:44 / 3:07 / 4:33; beat 4 starts at 273.97 s = 4:33.97) ✓.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: premultiplied alpha, straight alpha, associated alpha, alpha blending, texture filtering
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: series playlist until Ep26 publishes.

## Notes / anomalies
- Only the EN studio SRT exists in the production subtitles folder; translated studio SRTs were NOT present (same as Ep22–24). Plain SRTs for all 8 languages + EN studio staged as produced; translated studio files can be generated from the plain SRTs with the +10 s shift.
- Known open ruling item (not changed at staging): Ep25 beat 2 narration says "encoded space" where the series rule is "blend in gamma space" — recorded verbatim from the approved draft and flagged in the episode manifest; narration left as recorded pending the owner's ruling.
- Description's Previous line names Ep24 with its URL left as "[pending staging upload]" for the publishing chat to fill. No Next line (added when Ep26's URL exists).

## Package refresh — Dec 23, 2026 (Dec 23 review fixes)
- Video replaced with the rebuilt Mac final (Dec 23 fixes: performance sentence in beat 1, animated multiply-gate opening, formula-collapse animation, real-math beat-2 interpolation demo): `premultiplied-alpha-episode-landscape-with-intro-outro.mp4`, 12,425,855 B, verified duration **382.73 s**, 1 video + 1 audio + **8 subtitle streams**, full decode clean. (Supersedes the 367.60 s final above.)
- Subtitles refreshed from the current episode folder: plain SRTs copied (cue counts: en 106, es 92, fr 97, it 95, pa 86, pt-br 92, pt-pt 92, zh 73); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio is byte-identical to the production `premultiplied-alpha.en.studio.srt`).
- Spot-check: beat-1 "cheaper arithmetic" sentence present in EN studio (cue at 00:01:34,717) and ES studio ("También es una aritmética más barata…").
- Thumbnail and description unchanged. Package is ready for the publishing chat's re-upload; the Dec 22 upload (youtu.be/We69FrYJVJk) still carries the pre-fix cut.

## Visuals rework v2 — Dec 23, 2026 evening (owner-approved proposal)
- Owner approved the proposal `doc-review/ep25-opening-and-filtering-proposal-2026-12-23.md` on Dec 23, 2026 ("as proposed, keep the blue surround"). VISUALS ONLY — narration, script, timings and all subtitle files untouched; subtitle files in this package remain current.
- Beat 1: the Dec 23 multiply-gate opening is RETIRED (it tallied landings, not multiplications, and argued the premultiplied pattern). New opening: one hero element composited over a chain of four backdrop cards, twice — straight run tallies ×3/×6/×9/×12 "inside composites" with the front term lit per composite; storage moment adds the separate "Paid once, at storage ×3"; the premultiplied replay keeps the front-term slot EMPTY, tally ×0, and holds both tallies side by side. Hero ride chips, emission/occlusion dressing, formula collapse and closing band kept.
- Beat 2: stored-data reveal per panel (straight: warm disc in the full-strength blue field; premultiplied: black surround — surround stays BLUE (52, 92, 255) per the owner's explicit choice), a zoomed kernel band whose output texel is the true kernel mean of the stored arrays, and a chained staged shrink 240 → 168 → 118 → 82 → 58 px. Interpolation strip unchanged.
- Clips re-rendered on the VM at identical durations (beat1 109.70 s, beat2 83.23 s, full decode clean) and pushed to the Mac byte-verified with make_clips.py and manifest.md. Verification highlights: the two runs' finished stacks are pixel-identical in-process (rendered frames differ only by codec noise, mean 1.52); fringe means at 58 px from the rendered frame — straight (86.7, 42.2, 57.0) vs premultiplied (96.3, 40.0, 40.0): straight decisively bluer, same relationship as the Dec 23 baseline at 96 px.
- **The video in this package is NOT replaced** — François rebuilds premultiplied-alpha on the Mac first; expected final stays **382.73 s**. Current upload https://youtu.be/HrBtlo8aw8M stands until the rebuilt final is verified and the publishing chat runs the replacement pass.

## Package completion — Dec 23, 2026 (evening Mac build) — READY FOR REPLACEMENT UPLOAD

- François built the reworked episode on the Mac on Dec 23, 2026 (build-log SUMMARY: OK). The package video is now that Mac final: `premultiplied-alpha-episode-landscape-with-intro-outro.mp4`, verified duration **382.73 s** (ffprobe 382.733 s), 1 video + 1 audio + **8 subtitle streams** (ffprobe-verified in this pass).
- Chapters in `description.txt` verified against the current production `episodes/premultiplied-alpha/chapters.md` (0:10 / 1:59 / 3:22 / 4:48) ✓. EN subtitles in `subtitles/` verified against production: **106 cues** ✓.
- The earlier "video NOT replaced" note in this file is historical and resolved by this build. **This package is READY FOR REPLACEMENT UPLOAD** (unlisted replacement in the publishing chat's flow; the staged upload https://youtu.be/HrBtlo8aw8M still carries the previous cut; nothing public).

## Package refresh — Dec 24, 2026 (length trim) — READY FOR REPLACEMENT UPLOAD

- Owner decision (Dec 24, 2026, publishing chat): trim to under 5:00 before anything publishes. Plan approved as proposed: 814 → **602 words exactly** in production (all four beats re-recorded whole, Rueful Umbrella; cuts per `doc-review/alpha-trim-proposals-2026-12-24.md`). The tally opening and the filtering/fringe demo survive intact. Bundled wording fix applied in the same re-record: beat 2 now says "gamma space" (was "encoded space") in narration, captions and all subtitle tracks — the rulings-pile Ep25 item is closed.
- François built the trimmed episode on the Mac on Dec 24, 2026 (build-log-4.txt SUMMARY: all OK). The package video is now that Mac final: `premultiplied-alpha-episode-landscape-with-intro-outro.mp4`, 10,225,319 B, verified duration **292.37 s** (ffprobe 292.367 s), 1 video + 1 audio + **8 subtitle streams**, full decode clean.
- Subtitles refreshed from production: plain SRTs copied byte-identical (cue counts: en 83, es 73, fr 76, it 76, pa 69, pt-br 72, pt-pt 72, zh 56); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio byte-identical to the production `premultiplied-alpha.en.studio.srt`).
- Description regenerated from the current `episodes/premultiplied-alpha/chapters.md` (0:10 / 1:27 / 2:35 / 3:38). Previous line carries Ep24's CURRENT staged upload (https://youtu.be/QUab_ZMzXdc) — **CHAIN NOTE: this line must be re-pointed to Ep24's NEW upload ID when the replacement pass lands** (the publishing chat re-points chains after replacement, as in prior passes).
- Thumbnail unchanged (episode number/title card unchanged).
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/jLSVpWN3HtM still carries the 382.73 s Dec 23 evening cut until the publishing chat runs the replacement; nothing public.

## Card-match fix — Dec 27, 2026 (owner-ordered Alpha card verification)
The Dec 27 Ep25/26 swap was records-only, so this episode's published cut carried the card pair keyed to its OLD position 26 (measured intro/outro hue 223.1/223.1, Δ 0.0 — internally matched but one golden-angle slot off). Cards regenerated keyed to the CURRENT position 25 (nominal hue 60.2; measured 88.6/88.6, Δ 0.0, artwork offset +28.4 — in the healthy band), re-joined on the Mac (build-log-cardmatch-alpha-premultiplied-alpha.txt, SUMMARY OK). Package master replaced with the rebuilt final (md5 29e76bd0c3a03cfa40523c4dbf0e2b42, byte-identical to the Mac master), duration 292.367 s (canonical 292.37), 8 subtitle streams, thumbnail re-extracted at 6.5 s. Pre-fix final + old cards backed up at files/hidden_files/cardmatch-alpha-backup-2026-12-27/premultiplied-alpha/. READY FOR REPUBLISH (replacement upload) — the live Ep25 upload wg1SbPfwngI still carries the old-hue cards.
