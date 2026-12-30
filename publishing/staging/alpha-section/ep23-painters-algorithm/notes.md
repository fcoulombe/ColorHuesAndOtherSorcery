# Ep23 — What is Painter's Algorithm? — YouTube staging package

Staged Dec 22, 2026. STAGING ONLY — not uploaded.

## Final video
- File: `painters-algorithm-episode-landscape-with-intro-outro.mp4` (copied from the Mac final in `/Users/fcoulombe/src/ColorScienceBook/out/`; first upload attempt dropped on a transient device connection error, retry succeeded)
- Verified duration: 349.83 s (ffprobe 349.833 s; expected Mac duration 349.83 s) ✓
- Streams: 1 video (h264) + 1 audio (aac) + **8 subtitle streams** ✓

## Thumbnail
- File: `thumbnail.png` — settled intro-card frame extracted from the fetched final at 6.5 s (the 2.5 s frame is the series sting only, no episode number/title).
- Verified from the rendered frame itself: card reads **"Episode 23"** and **"What is Painter's Algorithm?"** — exact Title Case title from `build-tools/sections.json` ✓.
- Card hue: Ep23 golden-angle hue = ((23−1) × 137.508) mod 360 ≈ 145.2°. Accent rule sampled at **174.6°** (teal) ≈ series base orange (~27–35°) + 145.2° rotation ✓ — the golden-angle progression from Ep22's orange card is confirmed on the rendered frames.

## Subtitles (in `subtitles/`)
Copied from `episodes/painters-algorithm/subtitles/` — 9 files:
- `painters-algorithm.en.srt` (97 cues), `painters-algorithm.en.studio.srt` (97 cues, +10 s studio shift)
- `painters-algorithm.es.srt` (88), `painters-algorithm.fr.srt` (96), `painters-algorithm.it.srt` (89), `painters-algorithm.pa.srt` (81), `painters-algorithm.pt-br.srt` (88), `painters-algorithm.pt-pt.srt` (87), `painters-algorithm.zh.srt` (63)

Content check (all files): first cue starts at 0.00 s (plain) / 10.00 s (studio) ✓; first-beat text matches `script.md` / `script.<lang>.md` beat 1 in every language ✓ (zh is a verbatim prefix match; pa verified by direct text comparison); cues cover all 4 beats (boundaries 0 / 77.9 / 158.3 / 247.7 s plain time) and run to 332.6 s of the 333.2 s plain cut ✓.

## Chapters
From `episodes/painters-algorithm/chapters.md`, verified against beat starts (10 s intro + cumulative clip durations 77.9 / 80.4 / 89.4 / 85.5 s → 0:10 / 1:27 / 2:48 / 4:17) ✓.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: painter's algorithm, depth sorting, rendering order, z-buffer, hidden surface removal
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: series playlist until Ep24 publishes.

## Package refresh — Dec 23, 2026 (Dec 23 review fixes)
- Video replaced with the rebuilt Mac final (Dec 23 fixes: beat-3 overlapping-plank cycle visual, beat-4 front-to-back sentence added and re-recorded): `painters-algorithm-episode-landscape-with-intro-outro.mp4`, 17,467,431 B, verified duration **365.03 s**, 1 video + 1 audio + **8 subtitle streams**, full decode clean. (Supersedes the 349.83 s final above.)
- Subtitles refreshed from the current episode folder: plain SRTs copied (cue counts: en 101, es 91, fr 99, it 92, pa 84, pt-br 91, pt-pt 90, zh 66); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio is byte-identical to the production `painters-algorithm.en.studio.srt`).
- Spot-check: the new beat-4 sentence "For opaque surfaces the order stops mattering entirely —" present in EN studio (cue at 00:04:35,989) and FR studio ("Pour les surfaces opaques, l'ordre cesse entièrement de compter —", cue at 00:04:35,989).
- Thumbnail and description unchanged (chapters unchanged — beat 4 still starts 4:17). Package is ready for the publishing chat's re-upload; the current staged upload (youtu.be/fkxtoPKx26Q) still carries the pre-fix cut.

## Notes / anomalies
- Only the EN studio SRT exists in the production subtitles folder; translated studio SRTs were NOT present (same as Ep22). Plain SRTs for all 8 languages + EN studio staged as produced; translated studio files can be generated from the plain SRTs with the +10 s shift.
- Description's Previous line names Ep22 with its URL left as "[pending staging upload]" for the publishing chat to fill. No Next line (added when Ep24's URL exists).

## Package refresh — Dec 23, 2026 (beat-4 alpha-requires-painter rework)
- Beat 4 reworked per the owner-approved proposal (`doc-review/ep23-alpha-requires-painter-proposal-2026-12-23.md`): Z-buffer framing removed, beat retitled "Alpha Still Needs the Painter", new glass-over-car-interior demo; beat 4 re-recorded whole (Rueful Umbrella). The Dec 23 front-to-back sentence added earlier the same day was REMOVED in this rework (stated plainly in the episode manifest).
- **Video NOT replaced.** The package video is still the 365.03 s Mac final of the previous cut, and the current unlisted upload **https://youtu.be/_LSXDR4oL70** stands until François rebuilds Ep23 on the Mac. Expected new final after his rebuild: **375.77 s** (plain 358.77 s + 17 s cards).
- Subtitles refreshed from production: plain SRTs copied (cue counts: en 104, es 94, fr 101, it 95, pa 86, pt-br 96, pt-pt 94, zh 68); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio byte-identical to production). Spot-check: FR studio beat 4 opens at 00:04:17,380 with the new text; the new sentence "l'ordre est forcé" is present.
- Description: chapter line updated to "4:17 Alpha Still Needs the Painter" (beat starts unchanged); total runtime changes to ≈375.77 s once the new final lands.
- On the Mac rebuild, the replacement flow follows the established Alpha-section pattern: new UNLISTED upload with metadata/end screen copied from _LSXDR4oL70, Alpha playlist swap with order verified, Ep22's Next and Ep24's Previous re-pointed, old upload _LSXDR4oL70 deleted. Nothing public at any point.

## Package completion — Dec 23, 2026 (evening Mac build) — READY FOR REPLACEMENT UPLOAD

- François built the reworked episode on the Mac on Dec 23, 2026 (build-log SUMMARY: OK). The package video is now that Mac final: `painters-algorithm-episode-landscape-with-intro-outro.mp4`, verified duration **375.80 s** (ffprobe 375.800 s), 1 video + 1 audio + **8 subtitle streams** (ffprobe-verified in this pass).
- Chapters in `description.txt` verified against the current production `episodes/painters-algorithm/chapters.md` (0:10 / 1:27 / 2:48 / 4:17, beat 4 "Alpha Still Needs the Painter") ✓. EN subtitles in `subtitles/` verified against production: **104 cues** ✓.
- The earlier "video NOT replaced" note in this file is historical and resolved by this build. **This package is READY FOR REPLACEMENT UPLOAD** (unlisted replacement in the publishing chat's flow; the staged upload https://youtu.be/_LSXDR4oL70 still carries the previous cut; nothing public).

## Package refresh — Dec 24, 2026 (length trim) — READY FOR REPLACEMENT UPLOAD

- Owner decision (Dec 24, 2026, publishing chat): trim the staged Alpha episodes over 6 minutes to under 5:00 before anything publishes. Ep23 plan approved as proposed: 841 → 622 words target; production landed at **625 words** (all four beats re-recorded whole, Rueful Umbrella; cuts per `doc-review/alpha-trim-proposals-2026-12-24.md`).
- François built the trimmed episode on the Mac on Dec 24, 2026 (build-log-4.txt SUMMARY: all OK). The package video is now that Mac final: `painters-algorithm-episode-landscape-with-intro-outro.mp4`, 13,787,814 B, verified duration **281.73 s** (ffprobe 281.733 s), 1 video + 1 audio + **8 subtitle streams**, full decode clean.
- Subtitles refreshed from production: plain SRTs copied byte-identical (cue counts: en 79, es 74, fr 76, it 75, pa 72, pt-br 76, pt-pt 74, zh 51); all 8 studio SRTs regenerated with the +10 s shift (generated EN studio byte-identical to the production `painters-algorithm.en.studio.srt`).
- Description regenerated from the current `episodes/painters-algorithm/chapters.md` (0:10 / 1:04 / 1:57 / 2:57; beat 4 "Alpha Still Needs the Painter" kept). Previous line now carries Ep22's current staged upload (https://youtu.be/pxhFwZ1haEc) — Ep22 is NOT being replaced, so this chain line stays valid after the replacement pass.
- Thumbnail unchanged (episode number/title card unchanged).
- **This package is READY FOR REPLACEMENT UPLOAD.** The current staged upload https://youtu.be/HI6qdviqjXE still carries the 375.80 s Dec 23 evening cut until the publishing chat runs the replacement; nothing public.
