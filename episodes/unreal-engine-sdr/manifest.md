# What is SDR in Unreal Engine? — production manifest

Episode 166 (Color in Software appendix, Ep159–172; position 8 of
the section). Authored Dec 30, 2026 in the appendix wave,
mirroring the dissolve / working-color-space machinery file for
file. Inherited from the produced source episode "What is Color
in Unreal Engine?" (episodes/unreal-engine-color/).

## Narration
- 530 words total (beats 130 / 132 / 143 / 125),
  verified BEFORE recording — inside the 490–530 target band for
  this episode (prep sheet: ~520 w), under the 660 hard cap.
- Sentence counts [5, 5, 5, 6] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded).
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Inheritance and claims audit (source.md, written before recording)
Beats 1–2 carried over substantially from the produced source
script (~780 words) and tightened; beat 3 re-worded per the prep
sheet (ACEScg on its own terms; the OCIO-config idea named as the
appendix's destination in one clause, not cited as taught); the
source's beat 4 (the OCIO plug-in) dropped — its substance is the
finale's (Ep172) — and replaced by the SDR-presentation close,
which hands to Ep167, What is HDR in Unreal Engine?, by title
(the 4.15 notes' prepared HDR routes at 1000/2000 nits are the
bridge). Anchors: UE 4.15 release notes (filmic tone mapper,
LMT / reference rendering / output architecture, HDR routes);
UE5 documentation, Color Pipeline and Working Color Space pages
(linear sRGB default, ACEScg option, OCIO plug-in as pointer
only). Withheld: virtual-production claims, any ACES-episode
cross-reference, OCIO plug-in substance, per-display nit claims.
On-screen demos are computed in make_clips.py: one synthetic
linear HDR scene (plate linearized and gained, plus a computed
window glow) through the plain and filmic curves with computed
curve plots (beat 1); a log2 value ladder held in float and the
grade chips arranged around the curve at the presentation edge
(beat 2); two schematic chromaticity outlines with the same
texture chips re-interpreted by a computed matrix under each
space, and a lock motif (beat 3); three computed SDR
presentations of the same float scene (beat 4). The beat-3
outlines are schematic, as source.md records.

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 89.6
(position 8) — intro == outro hue, title only, no episode number.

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
  audited prep sheet and the produced source episode.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 241.500 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep166-unreal-engine-sdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
