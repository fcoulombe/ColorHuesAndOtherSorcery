# What is PSNR? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Measurement section ("Go", Dec 21, 2026; drafts provisionally
accepted Dec 20, 2026), on the approved draft
(files/doc-review/ep90-psnr-script-draft-2026-12-20.md), used verbatim. Final flat position
(definitive map, Dec 21, 2026): **Episode 90**, in the
Measurement section (89–93) of the 108-episode order. Card hue:
hue(90) = ((90−1)×137.508) mod 360 = 358.2°.

STATUS (Dec 21, 2026): PREP ONLY — per the owner's Dec 21, 2026
pipeline change, every production input is complete and verified in
this folder and the final build/join is NOT run here; François fires
one mega build_all on his Mac (canonical masters). NO finals in
files/out/ for this episode. Expected final duration ≈ 363.6 s
(intro 10 s + segments 81.04 / 79.22 / 90.61 / 96.74 + outro 6 s).

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (816 words, 4 beats; 13/10/15/11 sentences).
Draft-facts hedges honored exactly; facts are anchored in source.md.
The narration contains no episode-number or placement references —
no stale-placement flags. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 74.0 / 72.3 / 82.8 / 89.0 s; fitted at
ATEMPO 0.92. TAIL_PAD {1: 0.61, 2: 0.61, 3: 0.61} (measured: every
take's fitted trailing silence is 0.12 s; pads bring the first three
joins to ≈0.73 s of air, bridged by the room-tone bed in
build_umbrella.py). Loudness: applied by build_umbrella's series
chain (compressor + measured loudnorm + delivered-domain trim) at
build time, −16 LUFS / TP −1.5 target — takes are stored raw, as in
every other episode folder.

## TIMINGS note
timings.json is ESTIMATED (word-share model, source field says so):
the ASR make_timings.py (faster-whisper) was OOM-killed repeatedly
on the memory-saturated VM on Dec 21, 2026. Sentence windows and
word onsets are proportional estimates; re-run make_timings.py to
replace with ASR-anchored onsets before publishing if desired.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic register, no people,
no readable text): plate-screen.mp4 (dark-suite monitor, seascape). Programmatic overlays carry the
information: Drawn boat photograph damaged five real ways (brightness / contrast / blur / block-JPEG / noise), restaging the SSIM paper's 2004 demonstration. The SSIM comparison bars are schematic only — the draft deliberately withholds individual SSIM values; no SSIM numbers are printed.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 8.5 s of the 10 s cards)
- Landscape intro card: "Episode 90" and "What is PSNR?" seen
  exactly, Title Case; card artwork in the hue-358.2° family —
  hue OK (generator: make_intro_cards.py hue_for, sections.json).
- Portrait intro card: "What is PSNR?" only, no episode number, by
  design on portrait cards (verified on the measurement portrait;
  same generator settings for all five).

## INPUTS IN PLACE (verified Dec 21, 2026)
- script.md (verbatim draft), source.md, panels.py, make_clips.py,
  build_umbrella.py, make_timings.py, make_subtitles.py,
  join_umbrella.py, build.py — folder-root *.py sync to the Mac
  automatically.
- audio-umbrella/beat1–4.mp3 (recorded takes, above) — sync
  automatically. audio/ holds the 0-byte placeholders.
- clips/: plate + beat1–4.mp4 (rendered by make_clips.py) — sync
  automatically. SEE CLIPS STATUS BELOW.
- Cards: intro-card.mp4, intro-card-portrait.mp4,
  outro-card-landscape.mp4, outro-card-portrait.mp4 — do NOT sync;
  bulk push required.
- timings.json — does NOT sync; bulk push required.
- subtitles/: 8 SRTs + the English Studio SRT; script.<lang>.md ×7
  (machine-draft translations, sentence-aligned [13/10/15/11] in
  every language) — do NOT sync; bulk push required.
- chapters.md (this folder), manifest.md — do NOT sync; bulk push
  required.

## CLIPS STATUS
make_clips.py runs on the shared VM were OOM-killed repeatedly on
Dec 21, 2026 (memory saturated by ~8 concurrent production agents);
see the parent report for the current state per episode. If clips
are missing, run `python3 make_clips.py` in this folder (VM or Mac)
before build_all — build_all.py does NOT run make_clips.py.

## DEVIATIONS FROM THE DRAFT
None in the narration.
