# What is SDR in Blender? — production manifest

Episode 164 (Color in Software appendix, Ep159–172; position 6 of
the section). Produced Dec 30, 2026 in the appendix wave,
mirroring the dissolve machinery file for file. This episode is
the SDR half of the Blender pair, split from the PRODUCED
episodes/blender-color script (beats 2–3 inherited substantially,
beat 4's AgX material inherited, beat 1's framing re-aimed per the
prep sheet: OpenColorIO named once as the appendix's finale, no
spoken episode numbers).

## Narration
- 529 words total (beats 125 / 144 / 123 / 137), verified BEFORE
  recording — inside the 480–530 complex target band, under the
  660 hard cap.
- Sentence counts [8, 7, 9, 7] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded).
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
Inheritance: every load-bearing claim was anchored in the source
episode's audit (episodes/blender-color, produced Dec 21, 2026)
BEFORE that episode's recording, and the anchors are carried here
unchanged — the Blender Manual's Color Management chapter
(OpenColorIO ships inside Blender; images enter through named
color spaces; rendering and compositing in a scene-linear space;
the monitor shows a view), the working space as Linear Rec. 709,
the texture/data discipline (color textures converted, Non-Color
data untouched), floating-point renders kept in OpenEXR with the
view applied only on display-file export, Filmic (Troy Sobotka,
2017; gentle highlight roll-off, default view), AgX (Blender 4,
2023; some 16.5 stops, overexposed colors heading toward white;
Filmic retained, marked deprecated), Khronos PBR Neutral for
product work, and OpenColorIO configuration swapping — re-aimed
here to a single forward clause, no mechanism taught, because
OpenColorIO is the appendix's finale (Ep172). Dropped in the
tightening from the source's 778 words (none contradicted, only
omitted or re-aimed per the prep sheet): the declared-display
passage (sRGB monitors vs Apple Display P3), the additivity
example (two one-lamp renders), and the config-borrowing
mechanism. The source draft's withheld list is honored exactly.
On-screen demos are computed in make_clips.py: a schematic
pipeline diagram over the backdrop plate with the working-space
chip labeled Linear Rec. 709 (beat 1), one photo texture on a
test card converted against unconverted with data chips stamped
Non-Color and untouched and an OpenEXR chip holding values past
1 (beat 2), a high-range gradient through a plain clipping
conversion against a filmic-style computed S-curve roll-off with
curve plots beside (beat 3), and a saturated neon gradient pushed
toward white under a naive curve against an AgX-style
desaturating path (computed approximation, labeled schematic on
screen), plus a PBR Neutral chip (beat 4).

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 174.6
(section anchor 207.1, position 6) — intro == outro hue, title
only, no episode number.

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
- Final master: 250.167 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep164-blender-sdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
