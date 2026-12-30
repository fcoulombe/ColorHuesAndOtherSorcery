# What is RYB? — manifest

## XREF FIX — Dec 21, 2026 (color-first audit)
- Beat 4: "Episode 84's system took the trade" → "Episode 35's system took the trade" (CMYK is Ep35 under the color-first order). One of the 24 mechanical fixes approved by François (Dec 21, 2026, 21:00 EST) from files/doc-review/color-first-xref-audit-2026-12-21.md.
- Method: whole-beat re-record (Rueful Umbrella via umbrella_record.py; the changed phrase is a sub-sentence fragment — a standalone phrase take would carry fragment prosody). New beat4 take 89.76s raw (was 87.24s).
- timings.json derived for the first time (make_timings.py, faster-whisper small ASR, all four beats; sentence counts [9, 9, 9, 10]). Subtitles generated for the first time — all 8 tracks carry the corrected reference (fr "épisode 35", es/it "episodio 35", pt "episódio 35", zh "第 35 集", pa "ਐਪੀਸੋਡ 35"); script.<lang>.md ×7 generated with them.
- script.md, panels.py (NARR; DISPLAY derives) and make_subtitles.py tables updated.
- Note: beat clips were never rendered for this episode (clips/ holds plates only) — nothing to re-render; clip renders remain with the prep chain and will be timed from the new take + timings. Finals NOT rebuilt.

## Trim + first build — Dec 30, 2026

- Trim per files/doc-review/paint-prep-2026-12-29.md sketch (owner's Dec 29, 2026 "trim per the sketches" ruling): narration 793 → 650 words. Beat 2: 189 → 134 words (9 → 7 sentences; evidence list tightened, pivot sentence dropped). Beat 4: 232 → 145 words (10 → 7 sentences; Bauhaus/classroom compressed, designers/taste sentence dropped, closing pair merged).
- Beat 4's re-record lands the paint fact-check fix in the same pass: "Episode 35's system took the trade" → "Episode 79's system took the trade" (CMYK is Ep79 in the current 172 order). All 8 subtitle tracks regenerated from the trimmed tables (sentence counts [9, 7, 9, 7] in every language).
- Whole-beat re-records (Rueful Umbrella): beat2.mp3 56.24 s raw, beat4.mp3 58.20 s raw; timings re-derived (faster-whisper small). panels.py TAIL_PAD gained its missing beat-4 key (0.34) — without it make_clips could never render beat 4.
- Card regenerated: title-only, hue scheme v2 (Paint position 5, nominal 107.6°); the stale card printed "Episode 77" in series orange.
- Beat clips rendered for the first time (Mac, via a driver that repoints the font globals to ~/Library/Fonts): Dec 27 pattern-M1 gating was already in make_clips.py (beat-3 headline gated behind the header pill). One anchor corrected at build time: the Chevreul chip sat at word_start(2, 3, 8), ~8 s before he is named; moved to word_start(2, 4, 0) — lands on the spoken "Chevreul". Beat 2 re-rendered and the episode rebuilt to carry it.
- Built on the Mac (clean_all.py + build_all.py, ffmpeg-full first in PATH), serialized behind the ten-episode program via /tmp/chaos-build-lock. Finals: 299.533 s in BOTH orientations (gate ≤ 300 s, margin 0.47 s), 8 subtitle streams each. Landscape master md5 19d4aa73f9dca7daf6253ed3c7c915bc.
- Frame audit passed: beat-start gates at 0–3.8 s per beat (headline fully legible at 3.8 s, no pill collisions, incl. mid-transition frames), chips verified on their spoken words (Goethe, Chevreul, Itten), portrait spot-check clean.
- Package: files/publishing/staging/paint-section/ep82-ryb/ (master md5-verified, 16 subtitle files, thumbnail, description.txt reconciled Ep81 → Ep82 → Ep83).
- Pre-trim sources backed up in files/hidden_files/ryb-trim-backup-2026-12-29/ (MD5SUMS.txt, verified).
- Left untouched per the trim brief: beat 1's fact-check IMPRECISE "by the standards of the last two episodes" (the CMY standard was set by Ep79 and Ep81, not the immediately preceding pair) — rides any future Ep82 re-record batch if the owner wants it.
