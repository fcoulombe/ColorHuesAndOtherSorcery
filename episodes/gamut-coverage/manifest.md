# What is Gamut Coverage? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Measurement section ("Go", Dec 21, 2026; drafts provisionally
accepted Dec 20, 2026), on the approved draft
(files/doc-review/ep93-gamut-coverage-script-draft-2026-12-20.md), used verbatim. Final flat position
(definitive map, Dec 21, 2026): **Episode 93**, in the
Measurement section (89–93) of the 108-episode order. Card hue:
hue(93) = ((93−1)×137.508) mod 360 = 50.7°.

STATUS (Dec 21, 2026): PREP ONLY — per the owner's Dec 21, 2026
pipeline change, every production input is complete and verified in
this folder and the final build/join is NOT run here; François fires
one mega build_all on his Mac (canonical masters). NO finals in
files/out/ for this episode. Expected final duration ≈ 368.9 s
(intro 10 s + segments 85.52 / 91.09 / 97.87 / 78.43 + outro 6 s).

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (817 words, 4 beats; 11/11/11/8 sentences).
Draft-facts hedges honored exactly; facts are anchored in source.md.
The narration contains no episode-number or placement references —
no stale-placement flags. Spelling follows the owner's Dec 20, 2026
rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 78.1 / 83.2 / 89.5 / 72.2 s; fitted at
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
no readable text): plate-display.mp4 (wide-gamut display, dark room). Programmatic overlays carry the
information: Chromaticity work reusing the series' own data from episodes/dci-p3 (LOCUS, sRGB, P3, Rec.2020, Pointer boundary). Coverage figures are TFTCentral's CIE 1931 xy calculations (sRGB 69.4%, DCI-P3 86.9%, Rec.2020 99.9% of Pointer's gamut); the u'v' 85.5% figure appears only as the diagram-dependence contrast, as drafted.

## COVER VERIFICATION (owner requirement, Dec 20, 2026 — from the
rendered cards themselves, frames read at 8.5 s of the 10 s cards)
- Landscape intro card: "Episode 93" and "What is Gamut Coverage?" seen
  exactly, Title Case; card artwork in the hue-50.7° family —
  hue OK (generator: make_intro_cards.py hue_for, sections.json).
- Portrait intro card: "What is Gamut Coverage?" only, no episode number, by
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
  (machine-draft translations, sentence-aligned [11/11/11/8] in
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

## SENTENCE-SPLIT NOTE
Beat 2's "Rec. 2020" is split into two sentences by the series'
standard sentence splitter (same artifact as in the English
DISPLAY); translations mirror the split for alignment. No visual
change is anchored exactly at that boundary.
