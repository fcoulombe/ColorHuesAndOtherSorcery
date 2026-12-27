# What is Refraction: Dispersion and Critical Angle? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

## MERGE — Dec 27, 2026 (REFRACTION MERGE PASS)

**Episode 34** (168-episode order), created by combining What is
Dispersion? (former Ep34, slug dispersion) as beat 1 and What is the
Critical Angle? (former Ep35, slug total-internal-reflection) as
beat 2 — owner ruling, Color chat, Dec 27, 2026: "Actually, let's
combine dispersion and critical angles". Both source episodes were
themselves split off What is Refraction? on Dec 26, 2026. The two
source folders stay on disk untouched.

## NARRATION note
Rueful Umbrella, inherited verbatim, no splices, no re-records:
beat 1 = Dispersion's take (audio-umbrella/beat1.mp3, 1,360,100
bytes, 215 words / 9 sentences, recorded Dec 26, 2026 for the
split); beat 2 = Critical Angle's take (audio-umbrella/beat2.mp3,
1,382,372 bytes, 206 words / 13 sentences, inherited from the former
Refraction beat 4). SEAM AUDIT (Dec 27, 2026): Critical Angle's
beat opens cleanly mid-series ("Bending away from the normal has a
limit…") and its close ("Bend light, trap light — that is the
toolkit the lens episodes ahead will spend") remains true as the
merged episode's exit. Dispersion's closing summation ("But notice
what dispersion proves, because the whole series leans on it…")
reads as a beat-level summation rather than an episode close — a
judgment call, left as-is and flagged to the owner; no seam repair
was recorded. timings.json: the two episodes' ASR timings
concatenated (speech_end 90.652 / 92.0, atempo 0.92). TAIL_PAD
{1: 0.40} (beat 1 join pad = 0.70 − Dispersion's fitted trailing
tail 0.30; beat 2 is last) — identical in panels.py,
build_umbrella.py and make_clips.py.

## VISUALS note
make_clips.py: beat 1 is Dispersion's beat1 verbatim (prism plate
opening, index-vs-wavelength curve, prism fan, lens defect and
crown/flint doublet, programmatic prism finale — including the
Dec 27, 2026 in-flight 3D lens/doublet rework and smoothed finale,
inherited at clip level); beat 2 is Critical Angle's beat1 verbatim
re-based to beat 2 (trapped-light plate opening, glass-block
diagram, fiber plate, Dec 26 diamond scene). Clips:
clips/beat1.mp4 (Dispersion, full segment length), clips/beat2.mp4
(Critical Angle, the Mac-canonical copy from its verified final).
Plates: plate-prism.mp4 (beat 1); plate-trapped.mp4,
plate-fibers.mp4, plate-diamond.mp4 (beat 2). Font fix applied:
DejaVu bundled in fonts/, resolved episode-local first, system
fallback. Imports: PIL + numpy + stdlib only.

## SUBTITLES
make_subtitles.py tables are the two source episodes' tables
concatenated per beat (9 + 13 sentences per language, all 7
translation languages; pt-BR and pt-PT genuinely different texts
in both beats). Outputs:
subtitles/dispersion-and-critical-angle.<lang>.srt ×8 + the
.en.studio.srt. Translated scripts script.<lang>.md regenerated
by make_subtitles.py.

## CARDS / STATUS
Cards generated fresh in this pass as a MATCHED PAIR (owner
instruction, Dec 27, 2026): title-only (Dec 26, 2026 card ruling),
title "What is Refraction: Dispersion and Critical Angle?", hue
keyed to position 34 (217.8°) — intro hue == outro hue,
frame-verified from the rendered cards. Built on the Mac
(build-log-refraction-merge.txt); finals in out/.
