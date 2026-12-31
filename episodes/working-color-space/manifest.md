# What is a Working Color Space? — production manifest

Episode 159 (Color in Software appendix, Ep159–172; position 1 of
the section). Produced Dec 30, 2026 in the appendix wave,
mirroring the dissolve machinery file for file.

## Narration
- 501 words total (beats 123 / 131 / 105 / 142), verified BEFORE
  recording — inside the 480–530 complex-opener target band,
  under the 660 hard cap.
- Sentence counts [6, 7, 6, 5] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded).
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
The vocabulary is OpenColorIO's documentation vocabulary (color
spaces, roles, displays/views, input transforms); a working space
is the single linear, wide space where the math happens, chosen
once and load-bearing; ACES documentation serves as the worked
example of a framework built on the idea; data (masks, normals,
roughness) is never converted; rendering happens once, at the
end, per display. Withheld, notably: any claim that all tools
use OCIO (Resolve implements the architecture privately; Unity
largely stands outside OCIO), any specific working space's
primaries/encoding as "the" working space, and any OpenColorIO
substance beyond naming it as the appendix's last stop.
On-screen demos are computed in make_clips.py: per-tool tints
and gamma interpretations of the plate (beat 1), a log2 value
ladder and schematic space diagram (beat 2), a power-curve
input transform applied to color assets while data chips pass
bit-identical (beat 3), and three computed display transforms
of the same source numbers (beat 4).

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 207.1
(section anchor, position 1) — intro == outro hue, title only,
no episode number.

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
  audited prep sheet.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 231.133 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep159-working-color-space/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
