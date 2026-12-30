# HDR section cinematic redo — design spec (Dec 28, 2026)

Owner order (Dec 28, 2026, 14:06 EST): "we'll want to redo hdr with
nicer graphics and republish. Current one is just not impressive for
HDR." Approach = the standing post-Dec 28 cinematic approach (Cameras
package / Optics redo): every visual sequence rebuilt on CINEMATIC
photographic plates — dark, photographic, concept-true, no people, no
readable text — with the phenomenon composited into the scene and
graded to match. No bare Python renders, no flat diagram pages.
Diagrams that are genuinely diagrammatic (curves, gamut triangles, bit
layouts) survive as composited glass/panel overlays IN the scene,
never as a flat page on a bare background.

HDR honesty rule: range is demonstrated by graded passes over the
SAME plate (re-exposure / tone-curve passes computed from the plate's
own pixels, values measured where the narration states them). Never
fake brightness an SDR frame cannot hold; show the *difference*
between grades, which is what the narration actually claims.

OWNER CRITERION (Dec 28, 2026, 15:37 EST): "Ideally the cinematic
represent what it's trying to explain." The plate itself must SHOW
the phenomenon the beat explains — genuine extreme range in frame
for range material (sun or speculars against deep shadow in the
same shot), real clipping/blown highlights where clipping is the
subject, real banding-prone gradients where banding is the subject
— not decorative photographic wallpaper behind graphics. Where a
plate alone can't show it, the composited element must make the
plate demonstrate it. Final reports state, per episode, in one
line how the opening plate itself represents the concept, and flag
any episode where the plate could not be made to carry it.

OWNER ART DIRECTION (Dec 28, 2026, 15:38 EST): "HDR is about deep
contrast and shiny graphics so the cinematic should reflect that."
Section-wide grade: deep blacks with detail held in the shadows,
brilliant specular highlights, glossy/shiny surfaces (wet streets,
glass, metal, neon, screens in dark rooms) — the footage's own
contrast and shine embody the subject before any graphic appears.
Prefer plates with genuine in-frame range (a specular source and a
near-black region in the same shot); grade for punch, not the
flatter register used elsewhere in the series. Relayed to all
in-flight workers on landing; Ep17/Ep19 (already complete) are
assessed against it from their proof frames in the final report.

OWNER CLARIFICATION (Dec 28, 2026, 15:37 EST): "We had good hdr
graphics but they were kind of ugly." The existing episodes'
demonstration design (what each graphic shows, measures, and
proves, beat by beat) is GOOD and is preserved: this redo is a
re-skin, not a re-design. Same demonstrations, same measured
values and comparisons, re-expressed in the cinematic register.
No demonstration dropped for want of a plate; none invented where
the current one works. Final reports note, per episode, which
demonstrations were carried over as-is in substance. (This spec
was written from the current builds' demonstration structure, so
the clarification is a verification duty on every scene, and both
directives were relayed to all in-flight episode workers the
afternoon they landed; Ep17/Ep19, already complete, were built to
the same derived spec and are assessed against both directives in
the program's final report.)

## Untouched (hard)

Narration, audio, subtitles, timings, durations, cards. Only
`make_clips.py` changes per episode (a `build_umbrella.py` change is
a red flag — stop). Canonical totals (landscape with intro+outro):
Ep15 238.433 (7 subs) · Ep16 267.00 · Ep17 274.167 · Ep18 338.233 ·
Ep19 298.70 · Ep20 326.233 · Ep21 318.133 (8 subs each except Ep15).
Intro card 10 s, outro card 6 s, cards are the existing v2 files —
reuse, never regenerate.

Text discipline on every rebuilt scene (doc-review/
text-fix-patterns-2026-12-27.md): M1 hdr_gate() on all top-zone text
(pill window 0–2.9 s), M2 end-gated band lines (one owner of the
y=610 baseline), M3 chip/headline clearance ≥10 px measured, M4
sub-line gap rule, M5 bottom zone y 585–640 single owner, M6
shrink-to-fit chips (max_w = box − 24). Prefer Absorption's idioms:
window-gated elements, auto-sized chips. Verify with dense frames at
every beat start (local 0, 0.3, 1.5, 2.6, 2.75, 2.9, 3.2, 3.8 s) and
at every band-line successor anchor (−0.3 / 0 / +0.3 / +0.7 s).

Build: delete stale beat clips first (stale-clip trap), Mac over SSH
(`ssh -F /home/hatch/.ssh/config francois-mac`), PATH =
/opt/homebrew/opt/ffmpeg-full/bin FIRST. Push changed sources
byte-verified (md5 both sides). Builds serialize through the Mac
lock (see worker briefs) and never stall the Optics redo.

## Plate inventory

Existing (copy into the episode's clips/ as needed):
- plate-canyon.mp4 — hdr-color-data/clips (blazing sun canyon)
- plate-suite.mp4 — hdr-color-data/clips (grading suite)
- plate-gpu.mp4 — hdr-color-data/clips (GPU macro)
- plate-stage.mp4 — hdr-color-data/clips (film stage)
- beat1-plate-opening.mp4 / beat1-plate-stream.mp4 —
  swapchain-colorspace/clips (suite plates)
- plate-night.mp4 — iso/clips (rainy night street, photon plate)
- plate-film.mp4 — iso/clips (film/cinema plate)

New (generated Dec 28, 2026; 10 s, 1280×720, 24 fps):
- plate-window.mp4 — dark living room, blinding window, light shaft
  (video 8a582fe4) → plates staging dir
- plate-cinema.mp4 — theater, projector beam in haze, glowing screen
  (video d84fb67c) → ~/workspace/video-projects/d84fb67c-…/media-
  generation-hdr-cinema-theater-plate-0-….mp4 ✓ delivered
- plate-neon.mp4 — wet night street, abstract neon glow (video 73a098bc)
  ✗ NOT DELIVERED at redo time: the generation request capped at 6
  videos (both attempts refused). SUBSTITUTE, staged in the assets
  dir: plate-night.mp4 = iso/clips/plate-night.mp4 (rainy night
  street, the proven Ep60/61 plate) — used wherever this spec says
  plate-neon (Ep15 B3/B6, Ep16 B3).
  ✓ DELIVERED on the owner's retry order (Dec 28, 2026, 19:24 EST):
  new generation (video 16708713) — wet neon street, no readable
  text, deep blacks + speculars, frame-verified — landed in the
  assets dir as plate-neon.mp4 (md5 9b46558b6b4cf9e975a1f9d0eb7d9bd5)
  and Ep15 B3/B6 + Ep16 B3 were re-plated and rebuilt the same
  evening (Ep15 238.433 s / 7 subs; Ep16 267.000 s / 8 subs;
  packages refreshed). The substituted-plate masters are backed up
  in files/hidden_files/neon-replate-backup-2026-12-28/.
- plate-candles.mp4 — candlelit dark interior (video 07713232)
- plate-fireworks.mp4 — fireworks over dark water (video 34d6796e)
- plate-stadium.mp4 — night stadium, floodlights, green pitch (video 36d2a043)
- plate-tvroom.mp4 — dark living room, big TV glowing (video fef12acc)

Canonical copies land in files/assets-plates/hdr-cinematic-2026-12-28/
once each generation verifies; workers copy from there.

## Ep15 — hdr — "What is HDR?" (6 beats) — SPECIAL: master-derived

⚠️ The folder sources build the 250.200 s ALTERNATE cut (Dec 7 fact-
fix build). The published cut is 238.433 s and survives ONLY as the
master `episodes/hdr/out/hdr-episode-landscape-with-intro-outro.mp4`
(md5 e7706b8bbac7d475990c7c2270574d58; portrait 9631d467cacdd5b1cd58d8784cac6544).
DO NOT build this episode from folder sources. Method:
1. Extract from the published master: audio stream (copy), all 7
   subtitle streams (copy), intro segment (0–10.0 s) and outro
   segment (last 6.0 s) as video — cards therefore identical.
2. Beat boundaries inside the body (10.0–232.433 s): locate via the
   master's embedded EN subtitle cues grouped by panels.py's six
   beats + header-pill/scene-cut detection at the joins; sentence
   anchors for overlays come from those same embedded cues.
3. Render six new visual segments at those exact durations, join
   with the pipeline's crossfade recipe so the total lands on
   238.433 ± 0.05 s, mux with the extracted audio + subtitles.
4. Portrait: same treatment from the portrait master (portrait
   finals are the landscape body padded per the series recipe —
   if the portrait body equals the padded landscape body, derive
   portrait from the new landscape body with build-tools/
   portrait_native_frames.py; verify against the old portrait
   master's structure first).

Beats:
- B1 The package — plate-window. The window plate in two grades:
  SDR grade (window clipped to flat white, shadows crushed) →
  HDR grade (curtain detail in the window, shadow detail in the
  room) as the package is named. Three pillar chips (Transfer —
  PQ / HLG · Gamut — up to Rec. 2020 · Bit depth — 10 / 12-bit)
  over the plate; Rec. 2100 bracket closes the beat.
- B2 Gamut — plate-canyon. CIE 1931 panel composited as a glass
  overlay in-scene: 709 / P3 / 2020 triangles with the measured
  coverages 35.9 / 53.6 / 75.8% (TFTCentral CIE 1931 xy figures —
  do not substitute other numbers). 16-bit half-float + ACES chips.
- B3 PQ — plate-neon. PQ curve as a light-curve panel over the
  night street; marker sweeps code → nits (0–10,000). Banding demo
  computed from the plate: two gradient strips sampled off the
  plate's glow — 12-bit PQ smooth vs power-curve banded.
- B4 HLG — plate-stadium. HLG curve panel in-scene, gamma half /
  log half highlighted in turn; compat demo: the stadium plate
  re-graded as an SDR set shows it (watchable, highlights
  compressed along the log) vs the HDR grade.
- B5 Metadata — plate-cinema + scene frames from the section's
  plates (candles / fireworks / canyon / neon) as a film strip
  over the dark theater. One static card for the whole strip vs
  per-scene cards as the playhead crosses; each scene's brightest
  value measured off its own frame.
- B6 Dolby Vision — plate-cinema (or neon). Dual-layer composite:
  base layer = plate in SDR grade; enhancement layer = residual
  glow layer; they stack into the full grade as the narration
  describes the rebuild. 99% DCI-P3 coverage bar over the plate;
  closing line lands on "range, color, and instructions".

## Ep16 — pq — "What is PQ?" (4 beats; beats 62.97/60.73/59.07/67.47)

- B1 Absolute — plate-window. A luminance ruler composited beside
  the window: PQ codes pinned at measured plate luminances (code
  0 = black, 1.0 = 10,000 nits). Gamma inset: the same window
  re-graded at two display peaks (100 / 400 nits), its labels
  sliding, then greying out while the PQ ruler stays fixed.
- B2 Perceptual — plate-night (iso's rainy street; its photon
  machinery is the honest base) or plate-neon shadows. Barten
  threshold: equal-PERCEIVED-height step blocks laid over a real
  gradient strip sampled from the plate; beside it the power
  curve's steps alternate wasted / banding (a band flashes in the
  strip); bit counter ticks the power curve to 15, PQ stops at 10.
- B3 Shape — plate-neon. PQ EOTF curve on log axes as an in-scene
  panel over the night street; markers light in turn (0.50 →
  ~93 nits: shadow detail region of the plate lifts; 0.75 →
  ~1,000 nits: neon glow region; 1.00 → 10,000 nits: the brightest
  flare), final quarter of the code axis highlighted as highlight
  headroom. Formula + constants stay as side text (shown, never
  spoken) — panel over the plate, not a page.
- B4 Delivery — plate-suite. Mastering badges (1,000 / 4,000 /
  10,000 nits) pinned over the suite's monitor, which shows
  plate-window; a display tone-maps the window plate from a
  4,000-nit master down to its own peak over the ruler. Format
  slot stamped "Does not exist" (no PQ texture format); pipeline
  chain over the suite: linear render → tone map → shader block
  "PQ encode — written by hand" → swapchain tag clipped on.

## Ep17 — hlog — "What is HLOG?" (4 beats; 68.8/63.8/62.5/62.4)

- B1 Broadcast — plate-stadium. One signal from the floodlights
  fanning to composited screens (HDR TV / SDR set / stadium
  screen / phone insets at frame edges), same picture arriving
  unchanged; constraint stamps land as named ("One signal",
  "Live", "No grading pass", "SDR sets still watching"); greyed
  PQ ruler inset at the side, "Mastered content — the other
  problem". On-screen: Hybrid Log-Gamma (HLG); BBC + NHK;
  ITU-R BT.2100.
- B2 Hybrid curve — plate-tvroom. The HLG curve draws in two
  strokes on an in-scene panel: gamma segment through the lower
  half, knee at half signal, log segment above; below, the TV in
  the plate shows the SDR reading (lower curve only, normal
  picture) while a highlight that clips under pure gamma rolls
  off along the log. Piecewise definition as side text.
- B3 Scene-referred — plate-tvroom reworked: two composited
  display panels (500-nit and 2,000-nit classes) showing the same
  scene plate stretched to different heights, picture reading as
  the same scene; OOTF block inside each display, system-gamma
  dial higher on the brighter panel; metadata envelope fills on
  a ghosted PQ path while the HLG path's slot stays empty,
  stamped "No metadata".
- B4 Siblings — split screen over two plates: left plate-suite
  (PQ: grading suite, absolute ruler, metadata envelope, display
  tone mapping down), right plate-stadium (HLG: live feed, one
  signal, landing HDR on one screen and as an ordinary picture
  on an SDR screen). The two curves sit under their pipelines.

## Ep18 — hdr10-hdr10plus — "What is HDR10 and HDR10+?" (4 beats; 73.73/97.43/85.8/64.53)

- B1 Baseline — plate-cinema. Timeline (2014 dim, 2015 lit)
  over the theater; the recipe assembles around a film frame
  (frame = plate-canyon): PQ curve chip, Rec. 2020 triangle
  mini-panel, ten-step bit ramp, metadata block docking; parts
  lock into one badge; view widens to a row of screens + a disc
  case carrying the badge (composited panels over the plate).
- B2 Metadata steers — plate-window as "the film". ST 2086 panel
  (mastering primaries / white point / peak) + MaxCLL / MaxFALL
  measured off the plate itself (brightest pixel = sun flare
  region; frame average computed). The tone curve draws between
  the metadata endpoints and the TV's peak, and the plate
  re-grades through it live. Metadata off: the curve redraws
  twice, badly — hard clip (window blows to flat white) then
  uniform squash (whole plate dims) — then the planned curve
  returns. This beat is the section's honest-demo showcase.
- B3 Scene by scene — film strip of REAL scene plates under ONE
  static curve pinned by the explosion: plate-candles scenes
  squeezed dim/flat, plate-fireworks as the pinning scene. 2017:
  per-scene metadata blocks drop onto every scene; as the
  playhead crosses each cut the curve re-draws and the candle
  plate re-grades to its proper brightness at its own cut.
- B4 Extra layer — plate-tvroom with two composited TV panels:
  one stream (plate-neon cycling scene frames: neon → candles →
  fireworks) plays on both in sync; the HDR10 set lets the
  dynamic layer fall away unopened and plays under one fixed
  curve; the HDR10+ set opens both envelopes and re-draws its
  curve (and re-grades) at every cut.

## Ep19 — dolby-vision — "What is Dolby Vision?" (4 beats; 70.27/76.5/82.07/53.17)

- B1 PQ plus intent — plate-cinema. Layer stack over the
  theater: PQ block (ST 2084 — open standard, 12-bit badge) as
  base; enhancement slab slides in (dual-layer heritage) then
  dissolves away; single PQ layer + slim metadata envelope
  remains. The plate's grade shifts as each layer lands.
- B2 Trims — plate-candles as the film. First pass: one static
  HDR10 card over the whole strip, TV guessing (flatter grade).
  Re-run: a trim card clipped to EACH scene, authored at a
  colorist's desk (plate-suite inset); the TV panel reads the
  card for its "1,000-nit class" and the candles re-grade to
  follow the authored curve.
- B3 Open rival — one shared master (plate-canyon) feeding two
  pipelines composited over plate-tvroom's two panels: Dolby
  path (badge, "Licensed" stamp) and HDR10+ path (badge, "Open
  — royalty-free", ST 2094-40); both run per-scene cards and
  arrive at near-identical pictures on the two sets. Both paths
  equally lit — no winner highlighted (narration: no side taken).
- B4 A product — plate-cinema. Chain of five blocks (authoring
  tools / mastering display / encoder / decoder / display)
  composited over the theater, a certification stamp landing on
  each link, licence tag hanging from the chain. Closing split:
  bare PQ curve panel alone over plate-neon ("a standard — free
  to use") vs the same curve inside the full certified chain
  over plate-cinema ("a product").

## Ep20 — swapchain-colorspace — "What is VK_EXT_swapchain_colorspace?" (4 beats; 75.93/91.10/71.97/70.57)

Mostly cinematic already (Dec 14, 2026: beat 1 plate travel,
beats 2–3 suite composites). This pass:
1. **_SRGB SLIDE FIX (the fold-in).** Beat 1's declaration-tag
   diagram teaches a clean split — FORMAT = how the bits are
   stored | COLOR SPACE = what the values mean, with the
   transfer function living on the color-space side. That is
   wrong for _SRGB formats: VK_FORMAT_*_SRGB carries the sRGB
   transfer curve in the FORMAT itself (the Ep8 texture story;
   owner flag Dec 9, 2026; proposed scope: slide line + dual-fed
   transfer field). Fix in the beat-1 tag phase: the transfer-
   function field becomes DUAL-FED — a feed line from the FORMAT
   half joins the feed from the color-space half — and a slide
   line lands under the tag: "_SRGB formats are the exception:
   the transfer curve rides in the format itself." Exact wording
   on screen must stay factual and concise; narration does NOT
   change. Keep the stamp timing and the tag's existing motion;
   the dual feed lights when the two halves are named.
2. Beat 4 (surface-format list + display-path chain): if it
   still sits on a flat background, re-base it on the suite
   plate via the existing suite_base() idiom (beats 2–3
   treatment: plate slowed to span the beat, darkened, feathered
   backing panel). Panel content, wording and cues identical.
3. Verify beats 1–3 against the text patterns (they predate the
   Dec 27 audit fixes in part — the beat-3 stamp/label overlap
   was fixed Dec 9; re-check M1/M2/M5 on the rebuilt render).

## Ep21 — hdr-color-data — "What is HDR Color Data?" (4 beats; 62.23/73.4/87.63/78.17)

Already plate-based (Dec 20, 2026). Polish pass, not a rebuild:
- B1: drawn phases (clip wall at 1.0, shadow steps, integer
  combs) — if any phase sits on flat BG, re-base it over the
  canyon plate dimmed (plate is already the beat's environment).
- B2: the half-float bit anatomy is genuinely diagrammatic —
  keep it drawn, but composite it over plate-gpu darkened with
  the feathered backing (suite_base idiom) instead of flat BG,
  so the episode never leaves the photographic register.
- B3: drawn phases (below-zero number line, lamp pile) re-based
  over plate-gpu / plate-stage as B2; seed sentences stay on
  plate-suite; finishing chain stays over plate-gpu.
- B4: already over plate-gpu + plate-stage — verify only.
- If a beat already matches this spec, leave its renderer alone
  and record "verified, unchanged" for it.

## Staging packages

files/publishing/staging/hdr-section/<epNN-slug>/ per episode:
master (landscape with intro+outro, the new build), thumbnail.png
(landscape intro card settled frame, 1280×720), description.txt
("Episode N of Color, Hues, And Other Sorcery…" + chapters from
the episode's chapters.md — Ep15: chapters re-derived from the
published master's beat boundaries — + Previous/Next lines with
the CURRENT published URLs: Ep14 z4ZkvIZ2sOY · Ep15 YhsdEdisLnI ·
Ep16 BczwvIbXtqM · Ep17 kzpy06zX-CM · Ep18 4tG-GDHuD4o · Ep19
2UHbJlfDoiQ · Ep20 jn9Xdd9bGQo · Ep21 S-3LopbcTQk · Ep22
P7LgHzr_ilU; © line; hashtags), subtitles/ with the episode's
existing .srt + .studio.srt set copied unchanged (Ep15: only the
7-track set — single Portuguese track; do NOT fabricate pt-PT).
