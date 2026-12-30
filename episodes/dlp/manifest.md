# What is DLP? — Episode 75 (Projectors) [renumbered in the 172 order]

TRIM + FIRST BUILD Dec 29, 2026 (owner ruling: trim per the
projectors-prep sketches, then build and stage): narration trimmed
780 -> 694 words (beats 2 and 4 re-recorded whole, Rueful Umbrella;
beats 1 and 3 untouched). Beat 2 (188 -> 149 w, 9 -> 7 sentences):
the Hornbeck history passage (1977 -> 1987) compressed to two
sentences and the bit-plane summary sentences tightened. Beat 4
(218 -> 171 w, 10 -> 9 sentences): the light-source tour
(lamp / LED / laser-phosphor / RGB laser) tightened into three
sentences, the prism and XPR sentences tightened, the Cinema
sentence shortened to its deployment fact. Cross-references kept
exact (beat 3 close, beat 4 close "Next, three L C D" = Ep76).
Translations re-aligned sentence-for-sentence in all 7 languages.
Timings: re-run with the faster-whisper SMALL model on the Mac
(chaos-whisper-venv, python3.14) — first on the original takes
(sentence counts verified 9/9/10/10, speech ends within 0.07 s of
the base-model file), then again after the re-record (9/7/10/9).
Cards regenerated title-only, v2 hue 274.2 nominal (measured
~300 deg on the rendered card), intro = outro hue.
Collision fixes in make_clips.py (Dec 27 patterns): M1 hdr_gate()
on all four beat headlines; M6 shrink-to-fit in _chip (chip boxes
72 -> 88 px tall where the sub-line ink crossed the bottom edge);
(a) beat 1 closing line moved to (110, 148) at 30 px, clear of the
DMD chip (M3/M4); (b) beat 2 "Binary bit planes" label moved from
y=378 (struck by the beam polygon's lower edge) to y=150;
(c) beat 3 end chips (white segment / rainbow artifact) moved from
the headline line to the y=136 row (M3); beat 4 prism light-path
lines thickened 5/4 -> 8/7 (coarseness standard). Two more M3
collisions found in this pass's own frame audit and fixed: the
DLP Cinema chip covered the beat-4 headline tail (ink ends x=787,
chip x0 was 760) — chip moved to (760, 600, 1180, 688); the XPR
chip grazed its headline (ink ends x=855, chip x0 was 850) — chip
moved to x0=885. Frame re-audit on the final master (every beat
start at local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s plus all fixed
spots): clean. Known pre-existing item left as-is (not in the
prep audit): beat 1's "On — through the lens" label sits over the
mirror grid and reads poorly at small sizes.
Build: Mac, clean_all.py dlp + build_all.py dlp after explicit
make_clips.py (stale clips deleted first). Finals: landscape
with-intro-outro 297.70 s, portrait 297.73 s — both under the
5:00 gate (margin ~2.3 s); 8 subtitle tracks in each (en 85 cues).
Pre-trim backup: files/hidden_files/trim-build-backup-2026-12-29/dlp/
(sources, takes, timings, subtitles, cards + MD5SUMS.txt).
Staging package: files/publishing/staging/projectors-section/ep75-dlp/
(landscape master md5 ee5e8d9cd2a84797b2144a4f968b078f, byte-identical
to the Mac final; 8 plain + 8 studio subtitle files; thumbnail.png
from the card frame at 6.5 s; description.txt in the 172 order —
Previous Ep74 https://youtu.be/6RJ2qU4PThY, Next Ep76 via the
master-playlist placeholder). NOT uploaded — staging only.

--- original prep record (Dec 21, 2026, as Episode 68) ---

# What is DLP? — Episode 68 (Projectors)

PREP-READY Dec 21, 2026 (prep-only mode per the owner's Dec 21,
2026 pipeline change): every production input is in place in this
folder in the exact state build_all.py consumes; the final build
runs on the owner's Mac. No finals were produced on the VM and
nothing sits in files/out/ for this episode.

Source: owner-approved draft `doc-review/ep68-dlp-script-draft-2026-12-20.md`
(780 words), script.md verbatim from it, Wikipedia "Digital Light
Processing" governing (see source.md). Placement references in the
draft are current at the final numbers (DLP 32 after the Projectors
survey, 3LCD next) — no stale-placement flags.

Narration: Rueful Umbrella (`avocado_v2:vd2_somber_umbrella`),
recorded Dec 21, 2026 with build-tools/umbrella_record.py; raw takes
in audio-umbrella/ — beat1 66.40 s, beat2 70.72 s, beat3 70.40 s,
beat4 83.48 s. Loudness normalization (−16 LUFS / −1.5 dBTP, gentle
compressor + measured loudnorm) happens in build_umbrella.py at
build time, as for every episode. ATEMPO 0.92; TAIL_PAD empty
(panels and build agree).

Timings: ASR-anchored timings.json written Dec 21, 2026. NOTE: the
faster-whisper "small" model was repeatedly OOM-killed on the
shared VM (many production agents running concurrently); timings
were produced with the "base" model using the same alignment code
and word-timestamp pipeline — the workaround the sibling production
agents adopted the same day. Sentence counts match the script
exactly (9/9/10/10). If the owner wants small-model timings, delete
timings.json and re-run make_timings.py on a quiet machine; every
consumer falls back gracefully until then.

Visuals (make_clips.py, PIL/numpy, full segment length at 30 fps,
no looping): beat 1 the flipping DMD mirror grid with the on/off
beam paths; beat 2 binary bit planes 1–128 stacking into one
pixel's duty cycle; beat 3 the spinning RGB+white wheel, sequential
fields, the rainbow fringe on eye movement, the white segment's
cost; beat 4 the three-chip prism path, XPR half-pixel shifting
(8.3M addressable pixels), and the lamp/LED/laser-phosphor/RGB-laser
source family. Designation chips (DMD, XPR, DLP Cinema, Rainbow
artifact) fire at the spoken word via timings.json.

Subtitles: 8 tracks in subtitles/ (en default; es, fr, it, pa,
pt-br, pt-pt, zh) + dlp.en.studio.srt; translated scripts
script.<lang>.md ×7. Cue counts: en 94, fr 90, es 86, it 84,
pt-br 85, pt-pt 87, zh 59, pa 75. Translations are machine drafts,
sentence-aligned to the English (verified counts per beat).

Cards (verified from the rendered cards Dec 21, 2026): landscape
intro frame at 4.6 s read "Episode 32" on the pre-renumber card; cards were regenerated at the final number (Episode 68) by the Dec 21, 2026 final card run and the VM copies were not pushed + "What is DLP?" in the
episode hue 302.7° (golden angle for 32); portrait intro is
title-only, no number, per the owner's rule. Outro cards carry the
series lockup in the same hue, no episode number.

Chapters (chapters.md): 0:00 Intro · 0:10 A Chip Covered in Hinged
Mirrors · 1:22 Gray Built from Time · 2:39 One Chip, a Wheel, and
Color in Sequence · 3:56 Three Chips, Shifted Pixels, and New
Light. Fitted total ≈ 336 s (5:36) including intro/outro cards.

Files the 10-minute sync does NOT carry (push manually before the
Mac build): intro-card.mp4, intro-card-portrait.mp4,
outro-card-landscape.mp4, outro-card-portrait.mp4, timings.json,
script.md, script.<lang>.md ×7, subtitles/*.srt ×9, chapters.md,
manifest.md, source.md. (translations_data.py is a folder-root
*.py, so the sync carries it automatically.)
