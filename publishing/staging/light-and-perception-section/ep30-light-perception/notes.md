# Ep30 — What is Light and Perception? — YouTube staging package

Package prepared Dec 26, 2026, under the owner's instruction (Color chat, Dec 25, 2026): "When done, stage on YouTube like alpha but in its own playlist." **NOT UPLOADED** — with this package, all nine Light and Perception packages exist and the section is ready for the upload handoff to the publishing chat (see the section plan and checklist in `../STAGED.md`). Nothing in this package has been uploaded by production.

## Final video
- File: `light-perception-episode-landscape-with-intro-outro.mp4` — the card-rebuild queue's refreshed final from `episodes/light-perception/out/` (byte-identical copy, cmp-verified). The same final is also collected in `files/out/`.
- Verified duration: **230.33 s** (3:50). Recorded before the Dec 23, 2026 length standard but inside its 5:00 ceiling; no trim applies.
- Streams: 1 video (h264) + 1 audio (aac) + **7 subtitle streams** ✓ (ffprobe-verified) — see the subtitle note below.
- Portrait final (230.33 s, 7 subtitle streams) stays in the episode folder's `out/` for the feed platforms. No CRF-26 portrait preview exists for this episode (previews were made only for Ep36–38).

## Thumbnail
- File: `thumbnail.png` — settled portrait intro-card frame at 6.5 s, extracted from `episodes/light-perception/intro-card-portrait.mp4`.
- Verified from the rendered frame itself: card reads **"What is Light and Perception?"** (title only, no episode number — the portrait rule) ✓. The landscape card inside the final at 6.5 s carries the title and NO episode number ✓ (frame-verified) — this episode is in the EP_LABEL="" hue-only class, so no number appears on either card by design.
- Card hue: Ep30 golden-angle hue = ((30−1) × 137.508) mod 360 = **27.7°** (orange).

## Subtitles (in `subtitles/`) — 7-TRACK EPISODE, FLAGGED
**This episode has 7 subtitle tracks, not 8.** It belongs to the older production class with a **single Portuguese track** (`pt`) — there is no pt-BR/pt-PT split. Package exactly what exists: 14 files, the 7 plain SRTs copied byte-identical from `episodes/light-perception/subtitles/` (cmp-verified) plus 7 studio SRTs generated with the +10 s shift. (The production folder ships no studio files at all for this episode; the generated studio files come from the same verified shift that reproduces the production EN studio files byte-for-byte on the section's other episodes.) **Do not fabricate a pt-PT track at the upload pass** — publish 7/7.
- Cue counts: en 68, fr 60, es 57, it 58, pt 58, zh 45, pa 55.

## Chapters
The episode folder had no `chapters.md`; the chapter table was derived from the built segment durations and verified against the English SRT's beat starts (agreement within 0.03 s on all seven beats), and a `chapters.md` has been written into `episodes/light-perception/` with these values: 0:10 / 0:37 / 1:03 / 1:34 / 2:20 / 2:48 / 3:15 ✓ (as carried in `description.txt`). This episode has seven beats, so its description carries seven chapter lines after the Intro.

## Tags
Core set: color science, colour science, computer graphics, color theory, color grading, color space, gamut, rendering, vfx, digital color
Episode-specific: human visual system, rods and cones, trichromacy, LMS color space, color temperature, contrast perception, visible spectrum
Category: Science & Technology · AI disclosure: Yes (synthetic narration voice) · End screen: Ep31 (next episode).

## Chain actions for the staging upload (publishing chat, when the section handoff fires)
- Upload unlisted; insert into the new "Light and Perception" playlist at position 1 of 9 (section order Ep30–38) — this episode opens the section.
- This package's description carries the final-order chain with ONE link already filled: the Previous line names Ep29 Additive Blending WITH its staged URL (https://youtu.be/glX6x5gFUmE), because that upload exists (the link-only-where-an-upload-exists convention). The Next line names Ep31 Reflection in placeholder form (no URL — no upload exists yet). At the upload pass: fill the URL into this description's Next line and Ep31's Previous line once Ep31's upload ID exists, and re-point Ep29 Additive Blending's own Next line to this episode (its staged description currently chains forward inside Alpha; the re-point is part of the combined Alpha restage / this section's chain fill — see `../STAGED.md`).
- End screen on this upload: Next episode (Ep31).
