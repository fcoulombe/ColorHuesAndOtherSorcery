# What is HDR in Substance Painter? — production manifest

Episode 171 (Color in Software appendix, Ep159–172; position 13 of
the section). Produced Dec 30, 2026 in the appendix wave,
mirroring the dissolve machinery file for file.

## Narration
- 483 words total (beats 126 / 124 / 115 / 118), verified BEFORE
  recording — inside the series target band, under the 660 hard cap.
- Sentence counts [7, 6, 5, 7] in all 8 languages
  (make_subtitles.py asserts per beat; verified programmatically
  Dec 30, 2026 — FR/ES/IT/PT-BR/PT-PT/ZH/PA all [7, 6, 5, 7]).
- Rueful Umbrella takes: pending (not yet recorded).
  audio/beat1..4.mp3 are silent placeholders only (ffmpeg
  anullsrc), so the folder is import-/compile-clean before
  recording; they are NOT takes.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
The spine is Adobe's Substance 3D Painter color-management
documentation (the Color Management and Color Management with
OpenColorIO pages): separate import/export color-space defaults
for 8-bit, 16-bit and floating-point images; the viewport lit by
HDR environment maps whose color space can be overridden;
floating-point storage and export (EXR among the formats) keeping
scene-linear values past one, while an ordinary 8-bit export
clips everything past one to white; under the ACES 1.0.3 / 1.2
OCIO configurations Painter ships, the working space is ACEScg
(the Substance configuration's working space is Linear); and the
$colorSpace export keyword, which writes the export's color
space into the file name (shown literally on screen in beat 3;
the narration says "a color space keyword" in spoken form).
The 16-bit row in beat 3's export table is the integer middle
case (finer steps, same ceiling of one) — a derived presentation
of the documented per-depth export settings, not a separate doc
claim. Withheld, notably: any claim about painting HDR values
with specific brush tooling beyond the documented float storage /
import / export facts, any claim about which integer 16-bit
container a given export preset chooses, and version-specific UI
paths beyond the documented settings.
On-screen demos are computed in make_clips.py: a log2 value
ladder clipped at 1.0 in ordinary storage and continuing to
2 / 4 / 16 in float (beat 1, with an emissive-neon swatch and an
HDR environment chip), the same painted values under the
Substance–Linear and ACES–ACEScg working-space cards with the
ACEScg card framed as scene-referred (beat 2), one texture
exported three ways with the clipping / quantisation / float
preservation actually computed per export plus the filename
gaining its color-space stamp (beat 3), and the appendix arc —
five tool chips with their in / work / out answers collapsing
into one OpenColorIO config chip (beat 4).

## Handoff to Ep172 — and the ACES note
- Ep171 hands to Ep172 OpenColorIO BY TITLE only: beat 4 closes
  "That library is the subject of the series' final episode:
  What is OpenColorIO?" — no episode number is spoken.
- Ep171 contains NO ACES-episode reference. Verified Dec 30,
  2026 by grepping the narration (panels.py NARR / script.md):
  no "What is ACES", no "ACES episode", no "Aces is next", no
  episode-framed ACES mention of any kind. ACES appears only in
  beat 2 as the real-world configuration family Painter ships
  ("Choose one of the Aces configurations Painter ships, and
  the working space is ACEScg"), exactly as source.md records.
- Separate open item (NOT touched by this wave): Ep172's own
  "Aces is next" close is tracked by the parent as its own item.
  Nothing in this episode depends on it, and this authoring pass
  did not edit Ep172.

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 57.1
(position 13) — intro == outro hue, title only, no episode
number.

## Build
Pending — VM-side authoring only in this pass; no narration
recorded, no build run, nothing pushed.

## Frame audit
Pending (after build).

## Package
Pending (after build).

## Flags
- None for this episode. Spine claims all supported at the
  level stated in source.md; nothing invented beyond the
  audited prep sheet. The beat-3 16-bit row is flagged in
  source.md as a derived presentation, as above.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 225.500 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep171-substance-painter-hdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
