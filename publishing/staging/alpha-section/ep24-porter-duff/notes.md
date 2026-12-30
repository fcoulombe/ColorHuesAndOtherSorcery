# Ep24 — What is Porter-Duff? — YouTube staging package

Staged Dec 22, 2026. STAGING ONLY — not uploaded.

## Final video
- File: `porter-duff-episode-landscape-with-intro-outro.mp4` (copied from the Mac final in `/Users/fcoulombe/src/ColorScienceBook/out/`)
- Verified duration: 347.43 s (ffprobe 347.433 s; expected Mac duration 347.43 s) ✓
- Streams: 1 video (h264) + 1 audio (aac) + **8 subtitle streams** ✓

## Thumbnail
- File: `thumbnail.png` — settled intro-card frame extracted from the fetched final at 6.5 s (the 2.5 s frame is the series sting only, no episode number/title).
- Verified from the rendered frame itself: card reads **"Episode 24"** and **"What is Porter-Duff?"** — exact Title Case title from `build-tools/sections.json` ✓.
- Card hue: Ep24 golden-angle hue = ((24−1) × 137.508) mod 360 ≈ 282.7°. Accent rule sampled at **303.1°** (magenta) ≈ series base orange (~27°) + 282.7° rotation ✓ — golden-angle progression continues (Ep22 orange → Ep23 teal → Ep24 magenta).

## Subtitles (in `subtitles/`)
Copied from `episodes/porter-duff/subtitles/` — 9 files:
- `porter-duff.en.srt` (98 cues), `porter-duff.en.studio.srt` (98 cues, +10 s studio shift)
- `porter-duff.es.srt` (91), `porter-duff.fr.srt` (93), `porter-duff.it.srt` (92), `porter-duff.pa.srt` (78), `porter-duff.pt-br.srt` (88), `porter-duff.pt-pt.srt` (87), `porter-duff.zh.srt` (66)

Content check (all files): first cue starts at 0.00 s (plain) / 10.00 s (studio) ✓; first-beat text matches `script.md` / `script.<lang>.md` beat 1 in every language ✓ (zh prefix match; pa verified by direct text comparison); cues cover all 4 beats (boundaries 0 / 76.7 / 161.2 / 252.3 s plain time) and run to 330.1 s of the 330.7 s plain cut ✓.

## Chapters
From `episodes/porter-duff/chapters.md`, verified against beat starts (10 s intro + cumulative clip durations 76.7 / 84.5 / 91.1 / 78.4 s → 0:10 / 1:27 / 2:51 / 4:22) ✓.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: porter-duff compositing, compositing operators, alpha compositing, over operator, blend modes
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: series playlist until Ep25 publishes.

## Notes / anomalies
- Only the EN studio SRT exists in the production subtitles folder; translated studio SRTs were NOT present (same as Ep22–23). Plain SRTs for all 8 languages + EN studio staged as produced; translated studio files can be generated from the plain SRTs with the +10 s shift.
- Known narration note (not changed at staging): Ep24 beat 4 has a noted positional looseness in the cross-reference audit — narration left as recorded.
- Description's Previous line names Ep23 with its URL left as "[pending staging upload]" for the publishing chat to fill. No Next line (added when Ep25's URL exists).

## Package refresh — Dec 23, 2026 (Dec 23 review fixes)
- Video replaced with the rebuilt Mac final (Dec 23 fixes: beats 2–3 smoke-over-landscape operator examples, beat-4 Plus dedupe): `porter-duff-episode-landscape-with-intro-outro.mp4`, 13,841,441 B, verified duration **350.80 s**, 1 video + 1 audio + **8 subtitle streams**, full decode clean. (Supersedes the 347.43 s final above.)
- Subtitles refreshed from the current episode folder: plain SRTs copied (cue counts: en 99, es 91, fr 93, it 92, pa 79, pt-br 89, pt-pt 88, zh 67); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio is byte-identical to the production `porter-duff.en.studio.srt`).
- Spot-check: beat-4 "odd one out" passage present in EN studio (cue at 00:04:41,515) and FR studio ("C'est le cas à part de la famille — et il revient deux épisodes plus tard"); the stale "whole subject of the next episode" claim is absent.
- Thumbnail and description unchanged. Package is ready for the publishing chat's re-upload; the Dec 22 upload (youtu.be/8PZiftm0s6A) still carries the pre-fix cut.

---

## Update — Dec 23, 2026 (evening): gear-and-wash panels, animated finale, one successor sentence

Production rework landed on the VM and was pushed to the Mac (all files
byte-verified). **The video in this package is NOT replaced** — François
rebuilds porter-duff on the Mac first; the current staged upload
https://youtu.be/kPZl-mvYGf4 (lowercase L) stands until then.

- **Beat 3 (visuals only):** smoke-over-landscape panels replaced by the
  gear-and-wash pair (grey gear icon + amber paint wash) with the
  three-step choreography on the existing anchors; true _pd results
  pixel-verified (ATOP alpha == gear alpha to 6e-8; OUT exactly zero
  inside the gear; XOR's (1 − αf) grey ghost confirmed correct).
  clips/beat3.mp4 re-rendered at the identical 91.100 s, decode clean.
- **Beat 4 finale (visuals):** text-over-black replaced by the three
  vignettes (editor / OS window / game particle), the storage cascade,
  and the strip clicking into the Next chip. Frame-checked from the
  rendered clip.
- **Beat 4 narration (one sentence, owner-approved 18:07 EST):**
  "…opening the blend modes, where adding light is the whole subject."
  → "…as a whole episode of its own, where adding light is the whole
  subject." Beat 4 re-recorded whole (Rueful Umbrella), ASR-verified;
  timings re-derived (new S8/S9/S10 onsets 52.52 / 65.61 / 76.13).
  New expected final: **350.99 s** (was 350.80). Chapters unchanged.
- **Subtitles in this package refreshed** from the new production files
  (en 100, fr 94, es 92, it 93, pt-br 90, pt-pt 89, zh 67, pa 80 cues;
  translated studio SRTs regenerated at +10 s; beats 1–3 cues identical
  to the previous package in every language).
- Description/chapters: unchanged (beat starts did not move).

## Package completion — Dec 23, 2026 (evening Mac build) — READY FOR REPLACEMENT UPLOAD

- François built the reworked episode on the Mac on Dec 23, 2026 (build-log SUMMARY: OK). The package video is now that Mac final: `porter-duff-episode-landscape-with-intro-outro.mp4`, verified duration **351.03 s** (ffprobe 351.033 s), 1 video + 1 audio + **8 subtitle streams** (ffprobe-verified in this pass).
- Chapters in `description.txt` verified against the current production `episodes/porter-duff/chapters.md` (0:10 / 1:27 / 2:51 / 4:22) ✓. EN subtitles in `subtitles/` verified against production: **100 cues** ✓.
- The earlier "video NOT replaced" note in this file is historical and resolved by this build. **This package is READY FOR REPLACEMENT UPLOAD** (unlisted replacement in the publishing chat's flow; the staged upload https://youtu.be/kPZl-mvYGf4 still carries the previous cut; nothing public).

## Package refresh — Dec 24, 2026 (length trim) — READY FOR REPLACEMENT UPLOAD

- Owner decision (Dec 24, 2026): Ep24 added to the trim batch ("Trim Ep24 in the same batch"); plan approved as proposed ("Below 5 min is acceptable"): 805 → 633 words target; production landed at **635 words** (all four beats re-recorded whole, Rueful Umbrella; cuts per `doc-review/alpha-trim-proposals-2026-12-24.md`). Beat 3's operator definitions, the gear-icon/amber-wash demos, the beat-4 finale and the successor sentence to Ep26 survive verbatim.
- François built the trimmed episode on the Mac on Dec 24, 2026 (build-log-4.txt SUMMARY: all OK). The package video is now that Mac final: `porter-duff-episode-landscape-with-intro-outro.mp4`, 11,785,333 B, verified duration **285.53 s** (ffprobe 285.533 s), 1 video + 1 audio + **8 subtitle streams**, full decode clean.
- Subtitles refreshed from production: plain SRTs copied byte-identical (cue counts: en 81, es 72, fr 76, it 77, pa 64, pt-br 72, pt-pt 72, zh 56); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio byte-identical to the production `porter-duff.en.studio.srt`).
- Description regenerated from the current `episodes/porter-duff/chapters.md` (0:10 / 1:11 / 2:15 / 3:24). Previous line carries Ep23's CURRENT staged upload (https://youtu.be/HI6qdviqjXE) — **CHAIN NOTE: this line must be re-pointed to Ep23's NEW upload ID when the replacement pass lands** (the publishing chat re-points chains after replacement, as in prior passes).
- Thumbnail unchanged (episode number/title card unchanged).
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/QUab_ZMzXdc still carries the 351.03 s Dec 23 evening cut until the publishing chat runs the replacement; nothing public.
