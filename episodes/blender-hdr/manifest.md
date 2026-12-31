# What is HDR in Blender? — production manifest

Episode 165 (Color in Software appendix, Ep159–172; position 7 of
the section). Authored Dec 30, 2026 in the appendix production
wave, mirroring the working-color-space / dissolve machinery file
for file. This episode is the HDR half of the Blender pair
(Ep164 is the SDR half); a previous authoring attempt died in a
daemon restart before writing anything, leaving only stub.md —
this pass supersedes the stub (kept in the folder; its Ep154
numbering is the stale Dec 25 setup pass, production numbering
governs).

## Narration
- 507 words total (beats 120 / 130 / 125 / 132), counted exactly
  BEFORE recording — inside the 450–510 target band for this
  episode, under the 660 hard cap.
- Sentence counts [6, 6, 6, 6] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded). audio/
  holds silent placeholders only.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
Renders are scene-linear float with values past 1 (diffuse
white near 1, a lamp at 10, a sun disc at 1000 as the episode's
illustrative stops); OpenEXR is always stored scene-linear with
no view baked; AgX offers ~16.5 stops (carried from the produced
source episode's audit, figured in Ep164, named only here);
False Color is the manual's documented heat-map diagnostic of
scene intensity. VERSION-SPECIFIC, flagged as such in
source.md: current Blender (5.x manuals) lists HDR display
devices (Rec. 2100 PQ and Rec. 2100 HLG) and ACES 1.3 / 2.0
views, and working-space options include Linear Rec. 2020 and
ACEScg. Withheld, notably: ALL platform-by-platform HDR monitor
support claims (macOS / Windows / Wayland specifics are moving
targets) — the episode claims only that the current manuals
list the devices; also withheld: False Color numeric band
boundaries, nit values for any Blender display device, and any
ACES depth beyond the listed view names/versions. On-screen
demos are computed in make_clips.py: the log-spaced scene value
ladder with its stops and the SDR ceiling line at 1 (data above
drawn and labeled as kept), float addition (6 + 7 = 13) versus
addition after clipping to 1, the False Color band mapping
(black / blue / cyan / green / yellow / red / white), the
display-device and view chip menus, and the OpenEXR exit beside
a baked-view PNG chip.

## Cards
Pending. Intro/outro cards generated on the Mac build; hue
312.1 (appendix position 7) — intro == outro hue, title only,
no episode number.

## Build
Pending — VM-side authoring only in this pass; no narration
recorded, no build run, nothing pushed.

## Frame audit
Pending (after build).

## Package
Pending (after build).

## Flags
- Version-specific claims (Blender 5.x manual listings: HDR
  display devices, ACES 1.3 / 2.0 views, Linear Rec. 2020 /
  ACEScg working-space options) are flagged version-specific
  in source.md and phrased in the narration as what the
  current manuals list — re-verify against the then-current
  manual before recording if Blender's major version moves.
- No platform HDR-support claims anywhere, per the prep
  sheet's withheld item.
