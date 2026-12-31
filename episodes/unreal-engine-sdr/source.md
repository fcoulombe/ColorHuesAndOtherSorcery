# Source anchors — What is SDR in Unreal Engine? (Ep166)

Authored Dec 30, 2026 under the owner's commission of the same day.
Every load-bearing claim was audited against primary sources BEFORE
recording (checked Dec 30, 2026), per the appendix production prep
sheet (doc-review/appendix-production-prep-2026-12-30.md, Ep166).

## Inheritance

This episode inherits the PRODUCED source episode "What is Color
in Unreal Engine?" (episodes/unreal-engine-color/, script + source.md).
Beats 1–2 are carried over substantially and tightened (the source
script runs ~780 words; this episode runs 530). Beat 3 is re-worded
per the prep sheet: the ACEScg option is described on its own terms,
and the OCIO-config idea is named as this appendix's destination in
one clause — it is NOT cited as already taught. The source's beat 4
(the OpenColorIO plug-in) is NOT carried: its substance belongs to
the appendix finale (Ep172, OpenColorIO, produced), and this
episode's beat 4 is the new SDR-presentation close. Anchors below
are carried from the source episode's source.md and re-checked
against the prep sheet's Ep166 spine.

## Anchors

- **Unreal Engine 4.15 release notes (Epic, Feb 2017).** UE 4.15
  replaced the old tone mapper with a filmic tone mapper matching
  ACES, on by default for every project, with the old behavior
  restorable by a single console setting. The notes describe the
  frame's path through a look modification (LMT), a reference
  rendering, and an output stage — the ACES pipeline — with routes
  prepared for HDR displays at 1000 and 2000 nits. → beat 1 (the
  default, the path, the console setting, "almost nobody did" at
  the level of the source script's approved wording) and beat 4's
  close (the 4.15 notes already prepared the HDR routes — the
  bridge to Ep167, What is HDR in Unreal Engine?).
- **Unreal Engine documentation, Color Pipeline page (UE5 docs).**
  The renderer works in linear HDR; the tone mapper is applied at
  presentation, as a view, not baked into the scene; scene values
  are unclipped (a lamplit interior and a sunlit street in one
  frame, emissive surfaces far brighter than one). Post-process
  volumes carry the grading controls — exposure, white balance,
  lift and gain — operating around the curve; exposure is a stop
  control (one stop = twice the light at the curve). Textures:
  color textures authored in sRGB and converted to linear on the
  way in; data textures marked as data and left alone. The same
  unclipped scene can be presented for SDR or HDR displays without
  re-authoring. → beat 2, and beat 4's presentation close (the
  grade tunes the SDR presentation — dim room, bright room,
  broadcast-style — from the same scene data; the scene file is
  unchanged).
- **Unreal Engine documentation, Working Color Space page (UE5
  docs).** The working color space is a project setting. The
  default is linear sRGB (the Rec. 709 primaries with no encoding),
  suited to games authored and finished inside the engine. The
  alternative is ACEScg — wider (AP1) primaries, the space film
  renders are composited in — for productions sharing assets with
  a film pipeline. The setting is load-bearing: materials, lighting
  and the grade are authored against it, so productions choose it
  before the first texture and leave it alone. → beat 3. The
  beat-3 visual's two chromaticity outlines are SCHEMATIC (the
  AP1 outline is not plotted from published primaries in the
  demo); the narration claims only "wider", as the docs support.
- **OpenColorIO plug-in (UE5 docs) — pointer only.** Unreal ships
  an OCIO plug-in and can be pointed at a pipeline's config file.
  This episode names only the CONFIG IDEA, as the appendix's
  destination, in one clause in beat 3. The plug-in's substance
  (configuration assets, exposed views, viewport and movie render
  queue behaviour) is withheld here: it is Ep172's material, and
  the source episode's virtual-production framing is not carried.

## Deliberately not claimed

- ACES is never presented as an episode of this series (it is
  displaced); ACES the real-world system is named factually where
  the engine implements it (the 4.15 filmic mapper, the ACEScg
  working-space option). No "the friendlier Aces primaries from
  the Aces episode" cross-reference (the source script's wording)
  survives — beat 3 describes ACEScg on its own terms.
- No claim that the OCIO configuration idea was already taught
  earlier in the series; it is named only as this appendix's
  destination (the finale, Ep172).
- The source beat 1's closing argument (tone mapping as "the same
  subject" in games and film) and its "saturated colors keep their
  manners" line were cut for length, not for accuracy.
- No per-platform, per-display or nit-level claims about SDR
  presentation beyond the three presentation styles the close
  names (dim room / bright room / broadcast-style) as view
  settings over the same scene; no claim about any specific
  monitor's behaviour.
- No virtual-production, LED-wall or feature-film usage claims
  (the source beat 4's framing) — dropped with that beat.
