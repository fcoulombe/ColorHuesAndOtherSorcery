# Cameras Section — Staging Packages (assembled Dec 27, 2026)

Six produced episodes packaged from the canonical Mac masters
(`/Users/fcoulombe/src/ColorScienceBook/episodes/<slug>/out/`, the Dec 26, 2026
outro re-join batch builds). Each package folder holds the landscape
with-intro-outro master, `thumbnail.png` (extracted from the master at 6.5 s),
and `subtitles/` with 9 files (8 languages + English studio).

| Ep | Slug | Title | Duration (verified) | Subtitle streams | Master bytes |
|----|------|-------|--------------------|------------------|--------------|
| 56 | exposure | What is Exposure? | 347.97 s | 8 | 19,922,508 |
| 57 | shutter-speed | What is Shutter Speed? | 341.73 s | 8 | 26,169,301 |
| 58 | f-number | What is F-Number? | 351.53 s | 8 | 16,192,233 |
| 59 | iso | What is ISO? | 340.30 s | 8 | 18,012,428 |
| 60 | contrast | What is Contrast? | 345.73 s | 8 | 22,943,635 |
| 61 | white-balance | What is White Balance? | 351.23 s | 8 | 14,337,303 |

All durations match the canonical figures to within 0.01 s; all masters carry
8 embedded subtitle streams; pulled byte counts and md5s match the Mac
originals exactly. (Master bytes above are the Dec 27, 2026 card-rebuild
finals; durations and subtitle counts are unchanged from the originals.)

## ✅ FIXED (Dec 27, 2026) — baked intro cards carried stale episode numbers

The original packages' masters baked intro cards printing pre-restructure
episode numbers, uniformly 2 less than the current 169-order position:
Exposure "Episode 54", Shutter Speed "Episode 55", F-Number "Episode 56",
ISO "Episode 57", Contrast "Episode 58", White Balance "Episode 59".

Fixed Dec 27, 2026 under François's Dec 26, 2026 card ruling (no episode
number on any card), the same operation as the Dec 26 Alpha card rebuild:
intro cards regenerated title-only with the current generators at the
169-order hues (exposure 2.9°, shutter-speed 140.4°, f-number 278.0°,
iso 55.5°, contrast 193.0°, white-balance 330.5°). The outro cards also
needed regeneration: the Dec 26 outro pass had keyed their hues to the
pre-Optics-split positions (54–59), so they no longer matched the new
intros — all 12 outro cards were regenerated too, and intro/outro hue
pairs now match within ~1.5° per episode. All 24 card files were pushed
to the Mac md5-verified; the six episodes were rebuilt on the Mac
(clean_all.py + build_all.py, ffmpeg-full-first PATH; SUMMARY OK ×6,
737 s). Verified per episode: canonical duration preserved to 0.01 s,
8 subtitle streams, settled intro frame from each rebuilt final shows
the title-only card. Packages above refreshed from the rebuilt finals
(masters + 9 subtitle files each; thumbnails re-derived at 6.5 s).
Pre-rebuild Mac finals and card files are backed up with an md5
manifest at `files/hidden_files/cameras-card-rebuild-backup-2026-12-27/`.

## Not packaged

- **Ep53–55 (bayer-filter, demosaicing, camera-raw) were never commissioned
  for production** — no folders or finals exist. Out of scope.
- **The Ep52 → Ep53 seam is pending**: the Cameras section cannot chain from
  Optics until Ep53 exists. If the section is ever staged starting at Ep56,
  the Ep52 (Zoom Lens) Next line and the Ep56 Previous line need a decision.
