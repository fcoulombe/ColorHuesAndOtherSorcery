# Episode 20 — What is Light and Perception? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here to rebuild every output into `out/`;
`python3 make_clips.py` rebuilds the programmatic clips;
`python3 make_subtitles.py` rebuilds the translated scripts + SRTs.
(resume_build.py / fix_build.py are incident-recovery scripts from the
Nov 26, 2026 build — see Completion; build.py remains the canonical build.)

## Inputs
- `source.md` — verbatim manuscript section from the author's Google Doc
  ("Color Fundamental" tab): The Human Visual System / Light / Color
  Temperature / Contrast. Do not edit.
- `script.md` — narration per beat, paraphrased from source.md (never read
  verbatim). 469 words, 7 beats. Spaced spellings for TTS ("L M S",
  "R G B"); panels.py DISPLAY carries the caption text.
- `clips/beatN.mp4` — 1280x720, 10 s each, ALL programmatic
  (`make_clips.py`, PIL frame animation → ffmpeg; no generated video,
  no people, no Ken Burns):
  - beat1: visual-system flow — LIGHT → CORNEA+LENS → RETINA → OPTIC
    NERVE → VISUAL CORTEX boxes with a travelling light pulse; optical /
    neural halves labelled; detect → transduce → interpret phases cycle.
  - beat2: rods — eye cross-section under moonlight (shared eye scene,
    see the Nov 26, 2026 eye-scene note below): a pale beam enters the
    eye and lands on the retina; below, a magnified retina strip of tall
    rod cells lights up in a travelling wave, monochrome blue-grey.
  - beat3: cones — the same eye scene in daylight (sun, warm beam with
    red/green/blue spectrum rays): the magnified strip's tapered cone
    cells flare in L/M/S red/green/blue in a travelling wave.
  - beat4: LMS — one swatch feeding animated L/M/S response bars with
    live values, then mapping down to RGB bars; "LMS = input color space".
  - beat5: EM spectrum bar (radio → X-ray) with the visible slice
    highlighted + a zoomed visible band with a wavelength marker
    travelling 400→700 nm and a live nm readout.
  - beat6: black body — a matte sphere heating up: its glow colour and
    halo follow an eased log ramp 800→12000 K (bb_rgb, clamped at
    6600 K then blended to blue-white), with a large live Kelvin
    readout and a log temperature scale bar (candle 1900 K, tungsten
    3200 K, daylight 6500 K, blue sky 10000 K) with a moving marker.
  - beat7: contrast — two panels ("dim room" / "bright room") whose
    patch ratios (×1.00 / ×0.55 / ×0.28) stay fixed while the bright
    room's absolute illumination ramps ×1 → ×4.
  - Beat → clip assignment: 1→beat1 … 7→beat7 (identity).
  - text-baked: no (all text is programmatic PIL, re-renderable).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Regenerable from
  script.md; archived because voice renders vary slightly. NOTE: the
  first beat7 render came back 94.9 s of continuous speech for a 66-word
  beat (TTS loop anomaly) and was regenerated; the shipped beat7.mp3 is
  25.85 s, in line with the other beats.
- Series assets (shared, in `../../episode/`): sting MP4s (48k versions),
  cover `../../cover-page-image.png`.

## Build (build.py)
Same pipeline as Episodes 1–6:
1. Per beat: loop the clip to the narration length, narration slowed
   (atempo 0.92), stereo 48 kHz → `out/seg/segN.mp4` (1280x720), then a
   programmatic topic-header overlay (~2.9 s, inside the beat) →
   `segNr.mp4`. Headers: "The Human Visual System", "Rods — night
   vision", "Cones — daylight detail", "LMS — your input color space",
   "Light", "Color Temperature", "Contrast".
2. Concat → `out/ep7-light-perception-episode-landscape.mp4`; sting +
   2.5 s title card prepended → `-with-intro.mp4`; + outro →
   `-with-intro-outro.mp4`.
3. Portrait (owner pattern): NO persistent panel — blurred-pad full
   frame (blurred darkened fill behind the sharp full-width visual),
   portrait topic header over the first ~2.9 s, burned-in captions
   (.ass, word share, from panels.py) →
   `out/ep7-light-perception-episode-portrait-native.mp4` and its
   `-with-intro` / `-with-intro-outro` versions.
4. Title card: EP_LABEL "EPISODE 7", EP_TITLE "What is Light and Perception?"
   over the blurred darkened cover.

## Subtitles (make_subtitles.py)
- `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`,
  `script.zh.md`, `script.pa.md` — machine drafts, sentence-aligned 1:1
  with the English (38 sentences), each headed "Machine draft — native
  review recommended before publishing."
- `subtitles/ep7-light-perception.<lang>.srt` for en/fr/es/it/pt/zh/pa —
  one cue per sentence, word-share timing within each beat (character
  count for zh), beat offsets from the final segment durations, timed
  to the plain episode. 38 cues in every language; last cue ends at
  188.733 s vs the plain episode's 188.754 s.
- Punjabi has no TTS by design; its subtitle track is the primary
  localization.

## Completion (Nov 26, 2026)
- Built under extreme shared-VM contention (load average peaked ~35
  with all episodes building at once) and two service restarts:
  build.py was SIGTERM'd at seg6r (seg6r.mp4 left truncated at 262 KB);
  a first landscape concat therefore came out at 133.95 s (beats 6–7
  missing). resume_build.py rebuilt seg7 + portrait 1–5, then was
  itself killed at pseg6 (48-byte stub). fix_build.py regenerated
  seg6r (26.70 s ✓), re-concatenated the landscape (188.75 s ✓) and
  rebuilt pseg6–7; the final title card + joins were finished in a
  foreground pass. All outputs were then verified end-to-end (below),
  so the delivered files are unaffected by the incidents.
- Plain episode runtime: 188.75 s landscape (3:09), 188.79 s portrait;
  with-intro 197.29 / 197.32 s; with-intro-outro 203.29 / 203.32 s.
  Segment durations: 24.40 / 24.87 / 29.77 / 26.70 / 28.20 / 26.70 /
  28.10 s.

## Verification (Nov 26, 2026)
- Every `out/` file: video duration == audio duration within 0.004 s;
  audio stereo (2 ch) 48 kHz everywhere; 1280x720 / 720x1280.
- Volumedetect, 20 s windows, landscape with-intro-outro: no silent
  windows — sting window mean −19.9 dB, narration windows −31.6 to
  −32.9 dB, final outro window −17.7 dB (the 2.5 s silent title card
  sits inside the first window, by design).
- Frame grabs viewed (verify/): landscape beat 5 grabbed twice 5 s
  apart shows the spectrum marker + readout animating (560 nm →
  448 nm across the marker loop); landscape beat 6 shows the "Color
  Temperature" header over the black-body bar at 5140 K; portrait
  beats 3 and 6 show the blurred-pad full-frame pattern with burned-in
  captions and NO persistent panel.
- Subtitles: all 7 SRTs parse, 38 cues each (identical counts), last
  cue within 0.03 s of the plain episode duration.

## Known issues / source quality
- Source quality: solid reference material throughout (visual system,
  rods/cones + LMS framing, EM spectrum, black-body color temperature,
  relative-vs-absolute contrast) — no thin spots. The "LMS is the input
  color space" pipeline framing is the author's, kept as written.
- Portrait uses the ep5 blurred-pad pattern (task-sanctioned) rather
  than native portrait diagram compositions.
- Beat 6's 1800 K reference swatch renders orange-red rather than a
  deep red (approximate Kelvin→RGB function); the ramp and readouts
  are otherwise correct.
- The landscape topic header briefly overlaps the beat diagrams' own
  top title text on beats whose diagram title sits at the top of the
  frame (most visible on beat 6, "BLACK BODY — heated"). The header
  stays fully legible; cosmetic only (same as Episode 6).
- panels/beatN.png are legacy artefacts of the old portrait panel
  design (regenerated on panels.py import, unused by the current
  build).
- MAC SYNC: see the sync note appended below.

## Mac sync (Nov 26, 2026)
- SYNCED: the Mac (Francois's MacBook Pro) was online. The whole folder
  was copied to /Users/fcoulombe/src/ColorScienceBook/episodes/
  ep7-light-perception/ via files.write (all writes returned ok),
  skipping title_frames_*, out/seg, out/pseg, __pycache__ and the
  frames_anim/frames_port render scratch (regenerable via
  make_clips.py). No file exceeded 50 MB; no splitting needed.

## 30 fps re-render (Nov 26, 2026)
User flagged beat 1's travelling pulse as not smooth. Cause: make_clips.py
rendered PIL frames at 15 fps (N=150) and upconverted to 30 fps by frame
duplication, so the gold ball advanced ~22 px per distinct frame. Fix:
FPS 15->30, N 150->300 in make_clips.py (docstring updated); the ffmpeg
-r 30 output now matches the input rate, no duplication. All 7 beat clips
re-rendered. Also in b1 only: the DETECT -> TRANSDUCE -> INTERPRET phase
highlight no longer cycles on its own clock (int(t/3.3)); it is driven by
the ball's stage (over RETINA -> DETECT, over OPTIC NERVE -> TRANSDUCE,
over VISUAL CORTEX -> INTERPRET, before the retina none highlighted).
Verification: ffprobe on all 7 clips = 1280x720, avg_frame_rate 30/1,
10.000 s. Beat 1 ball centroid on consecutive frames 30-33: x = 409.5,
419.5, 430.5, 441.5 (steps +10/+11/+11 px, theory 1120/(3.4*30) = 11 px).
Frame at t=1.7 s: ball centre x=639.5 (inside RETINA box 540-750) with
DETECT lit orange (875 ACC-coloured px in its label region; TRANSDUCE and
INTERPRET 0). make_clips.py + all 7 clips synced to the Mac byte-verified
(make_clips.py 9,752 B; beat1 139,586; beat2 829,358; beat3 76,797;
beat4 84,102; beat5 104,536; beat6 187,171; beat7 103,420 B).

## Eye-scene redesign — beats 2, 3 and 6 (Nov 26, 2026)
User asked for the abstract rods/cones drawings to become a colourful
animation of an eye with light going in and lighting up the rods and
cones, and for beat 6 a black body visibly heating up with its glow
colour tracking the Kelvin number. Only b2()/b3()/b6() in make_clips.py
changed; other beats, narration and build scripts untouched.
- Shared eye scene (new helpers mix/add_glow/draw_eye/beam_poly/
  cell_wave): stylized eye in cross-section — cornea arc, iris + pupil,
  lens, vitreous, retina as an arc at the back, optic nerve stub. A
  soft beam (screen-blended blurred glow pass) enters from the left,
  bends at the lens, and converges to a crisp focal spot on the retina;
  below, a "RETINA — MAGNIFIED" strip of individual photoreceptor
  cells lights up in a left-to-right eased wave, then settles into a
  gently shimmering lit state (loop-friendly).
- Beat 2 (rods): deep-blue night palette, crescent moon source, faint
  cool beam; 26 tall slender rod cells flare pale blue-grey —
  brightness without colour, per the narration. Label "RODS".
- Beat 3 (cones): warm daylight palette, sun source, strong warm beam
  with three crisp red/green/blue spectrum rays converging to the
  spot; 24 tapered cone cells flare in repeating L/M/S red/green/blue.
  Label "CONES". (The old beat-3 L/M/S Gaussian response curves are
  gone; beat 4 still covers LMS.)
- Beat 6 (black body): matte sphere, centre-left, with radial
  self-glow shading, a halo and floor spill that grow with temperature,
  and a large live Kelvin readout ("COLOUR TEMPERATURE" / e.g.
  "5 950 K"). Temperature follows an eased LOG ramp 800→12000 K over
  7.5 s then holds (log spacing gives ember / candle / tungsten /
  daylight / blue-white each its share of the clip; a linear-eased ramp
  rushed the mid-range). Glow colour = bb_hot(K): the existing bb_rgb
  is used up to 6600 K (above that it pins red at 255 and goes
  magenta), then blended toward blue-white (186,206,255); a brightness
  factor (K-500)/2400 clamped [0.10, 1] keeps 800 K a dull ember.
  Below the readout, a log scale bar (1000–12000 K) with a bb_hot
  gradient and a moving marker; ticks: candle 1900 K, tungsten
  3200 K, daylight 6500 K, blue sky 10000 K (value labels + staggered
  names). This supersedes the old glowing-bar design and the
  "Known issues" 1800 K swatch note above.
- Verification: beats 2/3/6 re-rendered selectively (frames_anim dirs
  cleared first); ffprobe on all three = 1280x720, avg_frame_rate 30/1,
  10.000 s. Frame grabs viewed: beat 2 at 2 s (first rods lit, rest
  dark — wave readable), 5 s and 8 s (all rods lit, monochrome);
  beat 3 at 2 s (first cones flaring red/green/blue), 5 s and 8 s (all
  cones lit, spectrum rays + focal spot visible); beat 6 at 1 s
  (910 K, dull red ember, marker at bar start), 3 s (2 080 K, candle
  orange, marker just past the candle tick), 5 s (5 950 K, warm
  daylight white), 9 s (12 000 K held, blue-white, marker at bar end).
  Readout, glow colour and marker position agree at every grab.
- Mac sync (Nov 26, 2026): SYNCED byte-verified to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep7-light-perception/
  via files.write — make_clips.py 16,592 B; clips/beat2.mp4 160,664 B;
  clips/beat3.mp4 199,320 B; clips/beat6.mp4 354,389 B (bytes_written
  equals VM size on all four).

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 14 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=905 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-604, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 105.0° (accent lands at ~133.6° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (105°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 28, 2026 (manuscript-review fix — LMS≠RGB misconception, owner-approved): Beat 4 narration corrected at the source, per files/doc-review/manuscript-review-2026-11-28.md. OLD: "And conveniently, L M S maps naturally onto R G B." NEW: "But don't picture one cone type per R G B channel: it doesn't work that way. The L and M cones overlap heavily, and no primary talks to a single cone type. What R G B gives you is control: mix the three primaries, and you can dial in almost any L M S response you want." Changed: script.md, panels.py (NARR beat 4), make_subtitles.py (the fr/es/it/pt/zh/pa beat-4 sentence replaced by three aligned sentences). Beat 4 RE-RECORDED with Rueful Umbrella (avocado_v2:vd2_somber_umbrella): new take 42.19 s vs old 25.25 s — the growth is text-driven (75 → 121 words; speech rate consistent, ~172 vs ~178 wpm — NOT a dragged take). ASR QC pass: clean head, all sentences complete, no false start. Old take kept as audio-umbrella/beat4.mp3.bak. Subtitles regenerated via make_subtitles.py: all 7 SRTs + script.<lang>.md carry the corrected passage (EN cues land ~01:32, inside beat 4's window). Needs a clean rebuild (narration changed).

## Nov 28, 2026 — series reorder: this episode is now Episode 11 (was 7)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 295.1°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 11" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 6, 2026 — Folder renamed

Folder renamed ep22-light-perception → ep23-light-perception so the folder slug matches the episode number (Ep23), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 4 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).

## Cinematic plate — beat 3 (Dec 17, 2026)

Following the Dec 14, 2026 Ep20–23 / Ep28–29 wirings (owner-approved
proof, Dec 17, 2026): beat 3 (Cones — daylight detail) is now carried
by a generated plate, `clips/plate-landscape.mp4` (1280×720, 24 fps,
10 s, 18,257,034 B — one continuous landscape starting as monochrome
moonlight and blooming into full saturated colour as dawn rises, the
rods-to-cones transition itself), read through a `PlateReader`
(ffprobe-probed fps with fallback, ffmpeg rawvideo RGB24 pipe,
sequential reads; PIL + numpy + stdlib only, matching this episode's
existing imports). Source-time map over the 10 s clip: the monochrome
head is slowed and held under the opening (source 0–1.5 s over clip
0–3 s), the bloom plays through as the photopic narration lands
(source 1.5–8.5 s over clip 3–8 s), and the saturated tail slows to a
near-hold for the trichromacy close (source 8.5–9.9 s over clip
8–10 s); the build's loop crossfades cover the clip joins.
Programmatic overlays over a soft lower band carry the information:
"From Rods to Cones" (0.4 s), "Scotopic vision — brightness only, no
color" riding the monochrome head and crossfading at 3.0 s to
"Photopic vision — color and sharp detail" (3.8 s), "Three cone
types — L · M · S" (6.2 s), "Trichromacy — the basis of human color"
(8.4 s) — Title Case title, sentence case labels. The drawn cone
version is kept in make_clips.py as `_b3_diagram` (unused); beats 1,
2, 4, 5, 6, 7 are byte-identical to before (verified by diff against
the pre-plate backup — the LMS and spectrum beats stay diagrammatic,
as ruled). No make_portrait_clips.py exists in this episode and none
was added: portrait derives from the landscape segments in
build_umbrella.py (blurred-pad full frame, persistent portrait
header, burned-in captions), so the plate flows to portrait through
the production recipe unchanged. No narration, timing, or duration
changes. Verified on the VM: re-rendered clips/beat3.mp4 only
(2,999,854 B, 10.000 s, 1280×720, 30 fps; was 199,349 B); full-episode
test cut built with the production segment recipes in
~/workspace/ep24-light-perception-testCINE/ — plain cuts 213.287 s in
both orientations, with-intro-outro 230.333 s in both orientations,
exactly the episode's established 230.33 s total; frame-checked in
both orientations (monochrome head + scotopic label under the
"Cones — Daylight Detail" header, bloom + photopic label, full-colour
tail with the cone-type and trichromacy lines, portrait band +
header + captions, and the beat-2 rods and beat-4 LMS diagrams
unchanged). NOT staged or published — production finals rebuild on
the Mac with the standard clean+build block.

## Dec 19, 2026 — Renumbered: Episode 24 → Episode 23

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so Light and Perception is now Episode 23.
Folder renamed ep24-light-perception → ep23-light-perception
(two-phase rename); in-folder slug references updated throughout,
and the drawn corner label now reads "Episode 23 · Light and
Perception". Intro and outro cards regenerated at the new
number's golden-angle hue, 145.2° (was 282.7° at Episode 24).
Rebuilt on the VM the same day (owner away from his Mac; VM builds
authorized for now): landscape 230.333 s, portrait 230.333 s,
7 subtitle tracks (single Portuguese, no Hindi) — on the
established total.
Earlier entries in this manifest keep the old number/slug as
written at the time.
