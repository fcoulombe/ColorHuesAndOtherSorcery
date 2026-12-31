# Source anchors — What is HDR in Blender? (Ep165)

Authored Dec 30, 2026 in the appendix production wave. Every
load-bearing claim was audited BEFORE recording against the spine
in files/doc-review/appendix-production-prep-2026-12-30.md (Ep165
section), which records the Blender Manual's Color Management /
Color Spaces / Displays and Views pages (4.3–5.1 manuals) as read
Dec 30, 2026. The episode is the HDR half of the Blender pair;
the SDR half (Ep164, episodes/blender-sdr) and the produced
source episode (episodes/blender-color, script + source.md)
supply the shared architecture — scene-linear rendering, views
as renderings of the scene — and nothing beyond the audited
spine is claimed here.

## Audited spine (Blender Manual, Color Management)

- **Renders are scene-linear float.** Blender renders and
  composites in a scene-linear floating-point space, where a
  value of 1 is a reference point, not a ceiling: scene values
  pass 1 freely. → beat 1's ladder, drawn computed in
  make_clips.py at the episode's stated stops: diffuse white
  near 1, a bright lamp at 10, a sun disc at 1000. The lamp and
  sun figures are the episode's illustrative stops on that
  documented unbounded scale (a scene-referred scale has no
  fixed maximum to quote), not manual-given constants.
- **The SDR view is a compression, not the data.** A view
  (AgX, Filmic) renders the scene-linear data for a display;
  choosing an SDR view compresses the range into the screen's
  box without altering the underlying render. → beat 1's close:
  "The data above that line is still there, exactly as
  rendered." AgX's ~16.5 stops (Blender 4, 2023) are carried
  from the produced source episode's audit and belong to
  Ep164's beat 4; this episode names AgX only as the previous
  episode's view and claims no figure for it.
- **Headroom is spent in float.** Because lighting and
  compositing happen in scene-linear float, values past 1 add,
  multiply and grade cleanly; clipping to 1 first destroys the
  differences between bright values irreversibly. → beat 2's
  computed demo: 6 + 7 = 13 in float, versus both inputs
  collapsed to the same flat 1 after clipping. The numbers are
  the demo's own arithmetic, computed in make_clips.py, not a
  manual example.
- **False Color is the manual's documented heat-map
  diagnostic.** The False Color view renders scene intensity
  as a heat map — a banded false-color scale running from the
  dark end (black / blue) through the middle (green / yellow)
  to the top (red / white) — so the artist can read where the
  scene's intensity range actually sits. → beat 2's last two
  sentences and the computed band-mapping demo. The band colors
  named are the view's documented scale, in order; no numeric
  band boundaries are claimed, because the mapping is
  exposure-relative.
- **VERSION-SPECIFIC — HDR display devices and ACES views
  (current Blender, 5.x manuals).** The current manuals'
  Displays and Views documentation lists HDR display devices —
  Rec. 2100 PQ and Rec. 2100 HLG — alongside sRGB and
  Display P3, and lists ACES views (ACES 1.3 and ACES 2.0)
  alongside AgX. → beat 3, phrased in the narration exactly at
  that level: "Current Blender — Blender five — … its manual
  lists HDR display devices" and "current manuals list Aces
  views". These are claims about what the current manuals
  list, flagged version-specific here: they are not claimed
  for Blender 4.x or earlier, and no release date, minor
  version, or per-platform availability is claimed for them.
- **VERSION-SPECIFIC — widened working-space options (current
  Blender).** The current manuals' color-space options include
  Linear Rec. 2020 and ACEScg working spaces alongside the
  shipped Linear Rec. 709 working space audited in Ep164.
  → beat 3's close, at option level only ("are among its
  options"); no default is claimed to have changed.
- **OpenEXR is always stored scene-linear, with no view
  baked.** The manual's output documentation: an OpenEXR file
  stores the render scene-linear exactly, whatever view is on
  screen; display-referred files (PNG) have the view applied
  on the way out. → beat 4 entire: the EXR chip carries the
  scene's values past 1 into a grading tool while the PNG chip
  beside it shows the baked SDR view. DaVinci Resolve is named
  as the destination class — "this appendix's destination for
  that work" — with no Resolve settings, formats or workflow
  depth claimed here (that is Ep162/163's audited material).

## Deliberately not claimed (withheld per the prep sheet)

- **Platform-by-platform HDR monitor support claims** — which
  operating systems, window systems or hardware paths can
  actually present Blender's HDR display devices (macOS /
  Windows / Wayland specifics) are moving targets and are
  withheld entirely: the episode claims only that the current
  manuals LIST the HDR display devices, never that any given
  reader's machine can light one up.
- No claim that an HDR display device changes the render, the
  working space, or the stored file — beat 3 claims the view
  is computed for the brighter screen, nothing upstream.
- No ACES transform, version-history or config detail beyond
  the manual's listed view names and versions (ACES 1.3 /
  2.0) and the ACEScg working-space option; ACES is named as
  the real-world system Blender ships views for, never as an
  episode of this series (it is displaced).
- No numeric False Color band boundaries, no nit values for
  any Blender display device, and no claim about which file
  formats besides OpenEXR preserve the scene (the episode
  contrasts EXR with PNG only, as the manual's own pairing).

## Narration provenance

Original narration for this episode (507 words across four
beats — 120 / 130 / 125 / 132 — counted exactly before
recording; see manifest.md), written to the prep sheet's four
beats in order. Beat 1 opens from Ep164 by topic (the SDR views
were a compression of the data, not the data); beat 4 names
DaVinci Resolve as the grading destination and closes by
handing to "What is SDR in Unreal Engine?" by title. Spoken
forms: "Open E X R", "Blender five", "Rec. twenty-one
hundred", versions as words ("Aces one point three", "Aces two
point oh"); panels.py carries the DISPLAY forms. American
"color" throughout; no spoken episode numbers anywhere.
