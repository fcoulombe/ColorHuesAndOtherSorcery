# Optics 2D Construction Standard — Dec 28, 2026

Owner decision (Dec 28, 2026, 19:44–19:45 EST): "Redo all Optics
constructions as clean 2D diagrams." Acceptance test, in his words:
"It's explaining things I know and it's hard to understand" — a viewer
who already knows optics must parse every construction at a glance.
Refinements: (1) a lens's identity IS its profile shape — true
profiles, named on introduction, same scale in comparisons;
(2) the default ground is a CLEAN DARK PANEL — a plate sits under a
construction only when the plate is itself part of that explanation.

Applies to Ep42–51 (optics-lenses, convex-lens, real-image,
concave-lens, focal-length, angle-of-view, lens-aberration,
lens-coating, aspheric-lens, zoom-lens). Narration, audio, subtitles,
timings, canonical durations and v2 cards are UNCHANGED everywhere.
This is a visuals-only pass over the cinematic-redo masters (back
those up first — they are the baseline).

## 1. Ground

- Every ray/geometric construction sits on a clean dark panel:
  solid near-black (RGB ≈ (10, 10, 14)); a faint top gradient band
  is allowed (it also serves the header pill). NO photograph under a
  construction, with exactly two exceptions:
  - Ep48 lens-aberration: the branches-against-sky plate IS the test
    subject — it may stay, dimmed to ≤ 0.25 gain, under the
    demonstrations that image it (fringing / softness demos).
  - Ep47 angle-of-view: the vista IS the scene being measured — it
    may stay, dimmed to ≤ 0.30 gain, under the FOV measurement.
  Everywhere else, if the background doesn't belong to the
  explanation, it is out — even where the animation above it was
  fine. Openings and non-construction scenes keep their cinematic
  plates exactly as they are.

## 2. Lens identity = profile shape

- Draw the TRUE profile, from circular arcs, at hero size: lens
  height 280–340 px for a primary lens (never a sliver, never a
  tilted disc). Biconvex bulges both sides; biconcave is dished
  both sides; plano-convex / plano-concave have one flat face;
  meniscus is a crescent. Fill: glass blue (120, 170, 255) at alpha
  80–110; outline (200, 220, 255), width 6. Add the textbook lens
  symbol: small arrowheads at the rim ends, on the axis line
  (outward for convex, inward for concave).
- NAME the lens when it is introduced: an in-plane label at its
  first appearance, in step with the narration (use the episode's
  existing label wording where one exists; otherwise the name the
  script itself uses). The label sits clear of the glass and rays.
- Comparisons: both lenses at the SAME scale and profile
  convention, side by side or in identical framing — the shape
  difference is the visible point of the shot.
- PARENT SPHERE (owner teaching point, Dec 28, 2026, 19:49 EST):
  a lens surface is a curvature that can be extended to a sphere,
  and the sphere says something about the curvature. When a lens
  is introduced, and whenever curvature itself is the subject,
  extend the surface's arc — DASHED, in the surface's own color
  family — into its full circle in the 2D profile, with the
  CENTER OF CURVATURE marked (small cross + dot on the axis) and
  a radius line where the narration speaks of it. Strong curve =
  small sphere; flat curve = large sphere — the radius of
  curvature must be visible and comparable at a glance, in the
  same coarse language (dashed extension width 4, center mark,
  "C" label where the episode's wording names it). MANDATORY in
  Ep43 Convex Lens and Ep45 Concave Lens (each surface's sphere,
  at the lens's introduction), EXPECTED in Ep46 Focal Length
  (curvature meets power), and the KEY VISUAL in Ep50 Aspheric
  Lens: the aspheric profile drawn against its parent sphere so
  the departure from spherical is itself the visible subject.
  Elsewhere in the section: apply wherever a lens is first
  introduced or curvature is spoken of; skip where it would
  clutter a construction whose subject is not curvature.

## 3. Diagram language (one language for the whole section)

- Axis: horizontal, (172, 172, 168), width 3, arrowhead at the
  right end, spanning the construction.
- Real rays: GOLD (255, 214, 90), width 6 (an optional soft glow
  pass at width 12, alpha ≤ 60 underneath). Arrowheads on rays
  where direction matters.
- Virtual rays / back-projections: CYAN (90, 200, 255), DASHED
  (dash 16, gap 12), width 5.
- Object arrow: FG (240, 240, 235), width 8, standing on the axis.
  Real image arrow: solid GOLD, width 8. Virtual image arrow:
  CYAN, dashed outline, width 6.
- Focal points: tick across the axis (height 18, width 4) +
  label "F" (FR 24) just below the axis; a virtual focal point in
  CYAN with a dashed tick. Principal plane / H′ marks follow the
  same convention where an episode uses them.
- Screen: vertical bar width 10, EDGE outline, "Screen" label
  beside it. Eye: bold outline glyph (ellipse outline width 5 +
  iris), in the plane, at the side the narration looks from.
- Labels: FR 21–26 or FB 26 for headline-class labels, in the
  plane of the diagram, in verified-empty space — never on a ray,
  never on the glass, never inside y 585–640 while a band line is
  live (M5), never inside a chip box (M3/M4 clearances from
  text-fix-patterns-2026-12-27.md apply unchanged).

## 4. Build-up and exits

- Elements enter in the order the narration introduces them, at
  that sentence's anchor (fade/draw-in ≤ 0.8 s): ground/axis →
  lens (named) → object → rays → image / virtuals → eye / screen.
  One construction on screen at a time.
- If a beat changes construction, the old one fades out (≤ 0.6 s)
  before the new one enters.
- FINAL beat exit (the Ep44 pattern): the construction and every
  label/sub-line/chip tied to it fade fully out starting at the
  last sentence's anchor, complete within 1.5 s; the closing
  "Next —" / section-close lines then stand alone on the panel
  for the rest of the beat (the join freezes that clean frame and
  dissolves it into the outro card — nothing may still be live
  under the dissolve).
- Header pill gating (M1), band end-gates (M2) and all other
  text-fix patterns are unchanged and still apply.

## 5. Implementation and build

- Keep each episode's existing pipeline (render(), plate scenes,
  build_umbrella, make_subtitles, join_umbrella). Construction
  beats draw the 2D scene and bypass the plate composite (panel
  mode), or draw on the panel before compositing — whatever the
  episode's file structure makes cleanest; the shipped frame is
  what matters.
- Every existing on-screen text element keeps its wording, anchor
  and gating, EXCEPT where a text element is itself part of the
  old construction's clutter (a caption chip describing the
  construction, an inset) — those are removed with the
  construction and the removal is reported. (Precedent: Ep44's
  "The magnifying glass" chip.)
- ONE exception to frozen wording, already ordered: Ep44
  real-image's drawn line "Next — the lentil turned inside out"
  becomes "Next — the lens turned inside out" (make_clips.py
  only; the narration/subtitle occurrences of "lentil" are the
  recorded narration and stay — list them in the report).
- Backups BEFORE overwriting: the episode's current Mac masters
  (both orientations) + the VM staging package →
  files/hidden_files/optics-2d-backup-2026-12-28/<slug>/ with
  MD5SUMS.txt.
- Push changed sources to the Mac md5-verified. Delete stale beat
  clips before re-rendering (rm clips/beat*.mp4 and
  frames_anim/beat* on the Mac) — the stale-clip skip trap.
- Mac builds are SERIALIZED section-wide with a lock (another
  agent may be building a sibling episode):
  `while ! mkdir /tmp/chaos-build-lock 2>/dev/null; do sleep 20; done`
  … run build.py … `rmdir /tmp/chaos-build-lock` (release even on
  failure). SSH: `ssh -F /home/hatch/.ssh/config francois-mac`,
  PATH with /opt/homebrew/opt/ffmpeg-full/bin FIRST.
- Verify on the joined masters: duration within ±0.05 s of
  canonical; subtitle stream count unchanged; SRT files
  byte-identical to backup; intro/outro card files untouched
  (md5). Dense frames at every build-up step, every construction
  change, and the closing transition (last-sentence anchor −0.3 /
  at / +0.8 / +1.6 / beat end −0.3 / joined-master dissolve
  midpoint): no collisions, no hairlines, lens profile readable
  at a glance in every construction frame.
- Refresh the episode's staging package
  (files/publishing/staging/optics-section/epNN-<slug>/): replace
  the landscape master with the new build (md5-verified); cards,
  thumbnail, description and SRTs are unchanged.

## Canonical durations / subtitle counts

Ep42 optics-lenses 218.333 s, 7 tracks (single PT by design) ·
Ep43 convex-lens 163.800 s, 8 · Ep44 real-image 170.133 s, 8 ·
Ep45 concave-lens 290.900 s, 8 · Ep46 focal-length 178.533 s, 8 ·
Ep47 angle-of-view 184.800 s, 8 · Ep48 lens-aberration 290.367 s,
8 · Ep49 lens-coating 290.067 s, 8 · Ep50 aspheric-lens
291.900 s, 8 · Ep51 zoom-lens 295.300 s, 8.
