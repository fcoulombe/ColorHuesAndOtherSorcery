# Ep28 — What is Screen-Door Transparency? — YouTube staging package

**PACKAGE REFRESH — Dec 26, 2026 (cinematic-pass cut).** Owner instruction (Dec 26, 2026, Color chat): "Refresh staging if you have production ready material." This package now carries the **cinematic-pass cut**, which supersedes the Dec 25 fixed cut as the package's video source. **NOTHING NEW WAS UPLOADED by this refresh.** The staged upload `KOyBLitJCi0` still carries the Dec 25 cut — live unlisted at Alpha playlist position 6 — until the owner's verdict on the new cut and the replacement flow.

History: produced Dec 25, 2026 on the owner's commission via the publishing chat ("We need screen door to do final alpha review"); Dec 25 fix cut (beat-1 opening + beat-4 rework) staged as `KOyBLitJCi0`. On Dec 26 the owner rejected the fix cut's opening as not cinematic and widened the note to the whole episode's graphics; the cinematic pass was re-prepped for a Mac build at his direction ("Kill the VM pass — re-prep Screen-Door for a Mac build too").

## Final video — CINEMATIC-PASS CUT (current)
- Built on François's Mac Dec 26, 2026 (canonical masters). **Graphics pass only:** narration, audio, timings and subtitles identical to the Dec 25 cut. Photographic plates (rain-glass, sunlit canopy, weathered fence, dusk terrace) carry the same measured `sd_render` census (kept fractions exactly 0.2500 / 0.5000 / 0.7500, order-swap 0 differing pixels, accumulation error 0.5000 → 0.0497 — re-verified in the Mac build log's `[prep]` lines). Landscape intro card regenerated **title-only** under the Dec 26, 2026 card ruling (no episode number on any card, either orientation).
- Files in this package — pulled from the Mac via device `files.upload` and verified byte-identical (md5) to the pulled copies:
  - `screen-door-transparency-episode-landscape-with-intro-outro.mp4` — 35,885,595 B, md5 `b7c38eb6ff877baab681b150b9d948c6`. ffprobe duration **257.47 s** (4:17) ✓ — under the 5:00 ceiling. Streams: h264 1280×720 + aac + **8 subtitle streams** (eng, spa, fra, ita, pan, por, por, zho) ✓. Join self-checks OK in the Mac build log (video 257.47 s / audio 257.44 s).
  - `screen-door-transparency-episode-portrait-native-with-intro-outro.mp4` — 19,149,978 B, md5 `60c71cad638cd16d93414914bc7c3fe5`. ffprobe duration **257.53 s** ✓. Streams: h264 720×1280 + aac + **8 subtitle streams** ✓. Join self-checks OK (video 257.53 s / audio 257.47 s). *New to the package in this refresh — the Dec 25 package carried the landscape only, with the portrait referenced from the episode folder.*
- **Upload source of record:** the canonical masters on the Mac at `/Users/fcoulombe/src/ColorScienceBook/episodes/screen-door-transparency/out/` (same filenames). The package copies above are byte-identical pulls of those masters; the publishing chat's browser runs on the Mac and can pick the local files directly when the replacement flow runs.
- Superseded: the Dec 25 VM-built fixed cut (this package's previous landscape file) — replaced in place. A CRF-26 portrait preview of the new cut is at `episodes/screen-door-transparency/out/preview-ep28-portrait-crf26.mp4` on the VM (pulled from the Mac, duration-verified 257.53 s) and was delivered in the Color chat for the owner's verdict.

## Thumbnail
- File: `thumbnail.png` — **regenerated Dec 26, 2026**: settled portrait intro-card frame at 6.5 s extracted from the NEW portrait final (720×1280).
- Verified from the rendered frame itself: card reads **"What is Screen-Door Transparency?"** (title only, no episode number) ✓. The NEW landscape card is also title-only — verified from the landscape final at 6.5 s. This supersedes the Dec 25 note that the landscape card carried "Episode 28": the Dec 26, 2026 ruling removed episode numbers from all cards.
- Card hue: Ep28 golden-angle hue = ((28−1) × 137.508) mod 360 = **112.7°** (green) — unchanged.

## Subtitles (in `subtitles/`) — verified Dec 26, 2026, unchanged
16 files: the 8 plain SRTs plus the 8 studio SRTs (+10 s shift; first studio cue 00:00:10,000). Re-verified for this refresh: all 8 plain SRTs byte-identical to `episodes/screen-door-transparency/subtitles/` current outputs; the generated EN studio file byte-identical to the production `screen-door-transparency.en.studio.srt`; cue counts match the Mac build's embedded-track counts.
- Cue counts: en 71, fr 67, es 62, it 62, pt-br 65, pt-pt 65, zh 47, pa 55.
- Content check (Dec 25): tables written fresh for this episode's narration (sentence counts 10/7/8/7 in all 8 languages, pt-BR/pt-PT distinct) ✓.

## Chapters
From `episodes/screen-door-transparency/chapters.md`, verified against the built segment durations (65.88 / 57.53 / 61.65 / 55.37 s — identical in the Mac build): 0:10 / 1:15 / 2:13 / 3:15 ✓. `description.txt` unchanged (narration identical).

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: screen-door transparency, hashed alpha testing, stochastic transparency, alpha test, dithering, bayer matrix, alpha compositing, order-independent transparency
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: Ep29 (next episode).

## Chain actions for the replacement flow (publishing chat, after the owner's verdict on the cinematic cut)
- Upload the NEW landscape final unlisted; insert into the Alpha Compositing playlist `PLEmdnl-yWLnk` at position 6 (replacing `KOyBLitJCi0` in the final order 22–29); delete `KOyBLitJCi0` once the replacement is in place.
- This package's description already carries the final-order Previous/Next pair (Previous → Ep27 `dLnVpP8juC8`, Next → Ep29 `glX6x5gFUmE`). At the replacement, Ep27's Next and Ep29's Previous re-point to the new upload as part of the combined chain pass (and the "▶" prefix dropped from those two lines on Dec 25 gets normalized).
- End screen on the new upload: Next episode (Ep29).
