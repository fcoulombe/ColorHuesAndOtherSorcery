# What is CRT? — PREP manifest (Ep60)

Goal: this episode must be re-creatable from scratch from this folder.
PREP-ONLY state (owner pipeline change, Dec 21, 2026, 09:58 EST):
every production INPUT is complete and verified in this folder, and
the build STOPPED before build_umbrella.py / join_umbrella.py.
NO finals were produced. To finish: run
`python3 clean_all.py crt 2>&1 | tee build-log.txt` then
`PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py crt 2>&1 | tee -a build-log.txt`
on the Mac, which consumes the inputs below exactly as they sit.

Episode: **60**, Screens section (58–66), between "Screens Technology"
(59) and "What is LCD and Mini LED?" (61). Numbering is the COLOR-FIRST
order (Dec 21, 2026): this episode was Ep24 under the morning order.
Card hue for the final number: hue(60) = ((60−1)×137.508) mod 360 =
**193.0°** (applied automatically via build-tools/sections.json).

## NARRATION (recorded, in audio-umbrella/)
Rueful Umbrella, one take per beat, pre-existing complete (4/4):
beat1 65.48 s / 1,069,028 B · beat2 67.28 s / 1,097,828 B ·
beat3 87.28 s / 1,417,700 B · beat4 91.36 s / 1,482,980 B.
The narration contains no episode-number references; its closing
line hands off to the LCD episode, which is still the next episode
(61) under color-first. No stale references.
Loudness normalization is applied by build_umbrella.py's measured
loudnorm chain at build time (−16 LUFS / TP −1.5, series chain).

## TIMINGS (timings.json)
Sentence/word onsets for all 4 beats (speech ends: 70.848 / 72.826 /
94.543 / 99.065 s; sentence counts 11/9/10/12, matching script.md).
DEVIATION, flagged: timings were produced with faster-whisper
"base" (greedy decoding, char-anchored alignment) through
make_timings.py — the series' "small" model was OOM-killed
repeatedly under VM-wide memory contention (dozens of parallel
episode jobs); the timings.json source field documents this, per
the sibling-episode precedent.

## VISUALS (clips/beat1–4.mp4, rendered and ffprobe-verified)
All four clips 1280×720, durations 71.97 / 73.93 / 95.67 / 100.10 s
(each ≥ its fitted segment; build trims). Rendered on the VM with a
frame-resumable driver (stock make_clips.py restarts a beat from
frame 0 and was OOM-killed repeatedly under fleet contention; the
driver renders only missing frames and disables the plate reader's
unbounded frame cache at runtime — episode code on disk untouched).
Plate: clips/plate-crt.mp4 (cinematic CRT plate) carries the
opening/closing phases; programmatic overlays carry the information.

## CARDS — PENDING RENUMBER REGENERATION
The cards currently in this folder (intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4; 10.000 s, 1280×720 / 720×1280) are the
pre-renumber Ep24 cards: landscape reads "Episode 24 / What is
CRT?", portrait title-only; measured hue 308.2°/310.3° (the Ep24
hue). The parent's color-first renumber pass is regenerating cards
for all moved episodes at the new numbers/hues (Ep60 → 193.0°);
the regenerated cards must be verified from the rendered frames
(final number, exact Title Case title, hue, right episode) and
pushed before this episode is built. Card push held until the
parent's all-clear (Dec 21, 2026 renumber notice).

## SUBTITLES + TRANSLATED SCRIPTS
make_subtitles.py run: subtitles/crt.{en,es,fr,it,pa,pt-br,pt-pt,
zh}.srt (8 tracks; cues en 101, fr 97, es 94, it 93, pt-br 90,
pt-pt 94, zh 67, pa 89; plain tracks end 00:05:41,358) plus
crt.en.studio.srt (101 cues, +10.0 s card offset). Cue counts
verified from the files. Translated scripts script.{es,fr,it,pa,
pt-br,pt-pt,zh}.md present.

## NON-SYNCING FILES IN THIS FOLDER (bulk Mac push list)
Per the standing sync rules these do NOT propagate through Mac
sync and must be pushed explicitly with byte verification:
timings.json, script.md, script.{es,fr,it,pa,pt-br,pt-pt,zh}.md,
subtitles/*.srt (9 files), manifest.md, source.md, and the four
cards (HELD — see CARDS above). Pushed Dec 22, 2026 (all but
cards): see push verification in the Screens close-out report.

## FLAGS / DEVIATIONS
- Timings generated with whisper "base", not "small" (see TIMINGS).
- Cards are pre-renumber Ep24 cards; regeneration pending (see
  CARDS). Do NOT build until the Ep60 cards are in place.
- STOPPED before final build/join per the Dec 21, 2026 prep-only
  pipeline change: no out/ finals.

## TRIM + FIRST BUILD — Dec 29, 2026 (Ep67 in the 172 order)
Owner length-gate ruling (trim per screens-prep §2 sketch): narration
807 -> 632 words (-175; beats 150/111/193/178, sentence counts
11/9/10/12 -> 10/8/10/11 — beat 1's "no flat panel shares" sentence,
beat 2's broadcast-standards sentence and beat 4's gaming-backlights
sentence dropped, the rest shortened in place; make_clips anchors
remapped accordingly). All 4 beats re-recorded whole (Rueful Umbrella),
timings re-derived (faster-whisper base — small OOM-killed, as in the
prep precedent), subtitles regenerated in all 8 tracks + studio EN,
translations sentence-aligned to the new counts with clause-level
trims. No fact-check WRONG items existed for this episode; no other
content changed. Pre-trim backup:
files/hidden_files/trim-build-backup-2026-12-29/crt/ (MD5SUMS.txt).
Collision fixes in make_clips.py (text-fix-patterns-2026-12-27):
M1 hdr_gate on all beat-start headlines incl. the beat-1 plate
headline; M2/M5 — beat 1's "One spot at a time" chip end-gated at the
band line's anchor (was the audited overlap), beat 2's Kell band
end-gated at the progressive anchor; M6 shrink-to-fit in chip();
tube envelope thickened in beats 1/4 (polygon width 3->6, screen
face 3->5). Cards regenerated title-only, v2 hue_for = 245.4
generator degrees (measured on-card accent 274.3 deg), intro == outro.
Built on the Mac (make_clips explicit, stale clips deleted first;
clean_all + build_all): landscape with-intro-outro 295.03 s,
portrait 295.10 s — both <= 300 s; 8 subtitle tracks each; join v/a
checks OK. Frame re-audit (every beat start at local 0/0.3/1.5/2.6/
2.75/2.9/3.2/3.8 s + all collision windows): PASS, no collisions —
proof sheets in files/hidden_files/trim-build-proof-2026-12-29/crt/.
Staging package: publishing/staging/screens-section/ep67-crt/
(landscape master md5 c65d39f0bd3087ec203956a26982bd0d, 13,242,597 B,
md5-verified against the Mac master).
