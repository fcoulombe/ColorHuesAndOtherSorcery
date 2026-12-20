# Episode 5 — What is a Color Space? — build manifest

Goal: re-creatable from scratch from this folder. Run, in order:
`python3 make_clips.py` (animated clips) → `python3 build.py` (landscape +
title + joins; also writes panels/*.ass) → `python3 make_portrait.py`
(new-pattern portrait, overwrites build.py's portrait outputs) →
`python3 make_subtitles.py` (7-language SRTs + translated scripts).

## Inputs
- `source.md` — verbatim manuscript (Doc "Color Fundamental" tab). Do not edit.
- `script.md` — narration paraphrased from source.md, ~468 words, 6 beats.
  Spaced spellings for TTS ("s R G B", "O E T F"); panels.py DISPLAY is the
  caption version. Study material was episodes/ep1-intro/ (renamed from
  intro/) and episodes/ep3-hsv/.
- `audio/beatN.mp3` — TTS Helio (avocado_v2:MAI_03), atempo 0.92 in build.
  Raw durations 25.75 / 24.07 / 26.23 / 27.79 / 30.36 / 28.97 s.

## Visual standard compliance (owner corrections, Nov 25, 2026)
- v1 clips (static chromaticity stills + ffmpeg zoompan) were REJECTED and
  replaced. `make_clips.py` v2 renders PIL frames (1280x720, 15 fps, 10 s)
  where the diagram itself animates; NO Ken Burns / zoompan anywhere.
- Topic headers inside each beat's first ~3 s, from the Doc's subheadings:
  "What is a Color Space?", "Color Gamut", "Spectral Locus",
  "Primary Colors", "White Points", "Transfer Function".
- On-screen text throughout, rendered by code only (localizable): labels,
  axes note, wavelength (nm) and color-temperature (K) values updating live,
  primary coordinates, OETF/EOTF/OOTF labels. No text in generated clips.
- Beat animations: (1) same tuple shows two different device colors, then
  primaries + D65 white are pinned and the devices converge/agree;
  (2) sRGB triangle draws itself, a sample point orbits inside with live
  R/G/B mix bars; (3) spectral locus traces 380→700 nm with the wavelength
  readout updating, line of purples closes it, gamut triangle fades in;
  (4) sRGB triangle, then its green vertex animates to Adobe RGB's
  (0.21, 0.71) with coordinates updating, then Rec. 2020 draws in;
  (5) white-point marker travels D50↔D65 along the Planckian locus, K
  readout sweeps 5000–6500, triangle skews with it; (6) OETF / EOTF /
  OOTF curves trace progressively with a moving dot.
- Generated video (2 of the 8 allowed generations used): paint-swatch wall
  (`clips/beat1gen-swatches.mp4`) and prism splitting light
  (`clips/beat3gen.mp4`) — both archived as alternates, NOT used in the
  final cut (the animated diagrams depict the concepts directly).
  Prompts: swatches — "A wall of colorful paint swatch cards in a hardware
  store slowly panning across, hundreds of small rectangular color samples
  in rainbow order, no people, no readable text, no letters, no numbers";
  prism — "A glass prism on a dark table splitting a beam of white light
  into a vivid rainbow spectrum that slowly spreads across the surface,
  cinematic, no people, no text, no letters, no numbers".
- Chromaticity geometry is exact per the brief: CIE 1931 xy spectral locus
  points (380–700 nm, closed by the line of purples), sRGB
  R(0.640,0.330) G(0.300,0.600) B(0.150,0.060), Adobe RGB G(0.210,0.710),
  Rec. 2020 R(0.708,0.292) G(0.170,0.797) B(0.131,0.046), D65
  (0.3127,0.3290), D50 (0.3457,0.3585). Horseshoe interior fill is a
  schematic xy→RGB approximation (XYZ matrix + gamma, max-normalized).

## Portrait — NEW pattern (owner design correction, Nov 25, 2026)
`make_portrait.py` replaces the old Episode-1 panel design (persistent
720x1280 frame + 672x378 clip card + standing panel — panels.py frames in
`panels/` are retained only as the .ass caption source). New portrait:
the beat's animated visual fills the 720x1280 frame via blurred-pad
(blurred/darkened enlargement fills the frame, sharp visual full-width at
centre), the topic header appears inside the clip at beat start, key
labels live inside the animated visual, burned-in .ass captions unchanged.
Segment durations identical to landscape (177.454 s plain).

## Build outputs (out/)
- ep5-color-space-episode-landscape.mp4 — 177.454 s, 1280x720
- ep5-color-space-episode-landscape-with-intro.mp4 — 185.989 s
- ep5-color-space-episode-landscape-with-intro-outro.mp4 — 191.990 s
- ep5-color-space-episode-portrait-native.mp4 — 177.454 s, 720x1280
- ep5-color-space-episode-portrait-native-with-intro.mp4 — 185.989 s
- ep5-color-space-episode-portrait-native-with-intro-outro.mp4 — 191.990 s
Title card: EPISODE 5 / "What is a Color Space?", 2.5 s silent stereo,
title-landscape.mp4 / title-portrait.mp4. Shared sting/outro from
../../episode/ via -48k stream-copy concat. All segments stereo 48 kHz,
narration atempo 0.92.

## Verification (Nov 25, 2026)
- Every out/*.mp4: ffprobe video duration == audio duration within 0.03 s;
  audio channels == 2 everywhere; dimensions as above.
- Volumedetect, landscape with-intro-outro, 20 s windows: sting window
  −19.8 dB, narration windows −31.4…−32.7 dB, outro window −19.2 dB —
  no silent windows.
- Frame grabs viewed (verify/): landscape beats 3 and 5, portrait beats 1
  and 3 — headers, labels, captions and diagrams all legible and correct.

## Subtitles (7 languages)
- script.fr/es/it/pt/zh/pa.md — sentence-aligned 1:1 translations, each
  headed "Machine draft — native review recommended before publishing.",
  glossary renderings (color space = espace de couleur / espacio de
  color / spazio colore / espaço de cor / 色彩空间 / ਰੰਗ ਸਪੇਸ). Punjabi
  uses English loanwords for OETF/EOTF/gamut per glossary notes; pa has
  no TTS, subtitles are its primary localization.
- subtitles/ep5-color-space.{en,fr,es,it,pt,zh,pa}.srt — sentence-level,
  one cue per sentence, word-share timing per beat. Verified: all parse,
  35 cues in every language (identical counts), last cue ends 177.433 s
  vs plain episode 177.454 s (within 0.5 s).

## QA fix (Nov 26)
Independent QA audit (frame-verified, `~/workspace/qa-audit/sheet_ep5-color-space.png`)
found two beat-4 defects; both fixed in `make_clips.py` (`b4()`), beat 4
only re-rendered, all outputs rebuilt. This section supersedes the beat-4
animation description and the beat-4 known-issue bullet below.
- **Wrong printed coordinate:** during the sRGB→Adobe transition phase
  (clip t 3.5–7.5 s) the on-screen label printed the *interpolated*
  animating green value — a mid-transition frame read "Adobe RGB ·
  G (0.25, 0.66)", which is not any real primary. The drawn vertex was
  always correct (animates (0.30, 0.60) → (0.21, 0.71)). Fix: the label
  now prints Adobe RGB's fixed green primary "G (0.21, 0.71)" throughout
  the Adobe phase (transition and hold). The vertex animation is
  unchanged.
- **Rec. 2020 removed from beat 4:** the final phase (clip t ≥ 7.5 s)
  previously drew a Rec. 2020 triangle labelled "widest of the three"
  that the narration never mentions. Removed (landscape + portrait).
  The phase now holds the finished Adobe RGB comparison (sRGB faint +
  Adobe triangle, "G (0.21, 0.71)", "greener green → bigger gamut",
  "same RGB model — different primaries, different space"). Everything
  else in the beat is identical; clip remains 150 frames / 10.000 s.
- **Coordinate checklist (every printed/drawn coordinate in the
  episode, re-checked):** sRGB R (0.64, 0.33) ✓, sRGB G printed
  (0.30, 0.60) ✓, sRGB B (0.15, 0.06) ✓ (R/B are drawn vertices from
  the `SRGB` constant in `make_clips.py`/`panels.py`, not printed text),
  Adobe RGB G (0.21, 0.71) ✓ after fix, D65 (0.3127, 0.3290) ✓,
  D50 (0.3457, 0.3585) ✓ (beat 5 constants + printed 6500 K / 5000 K
  labels ✓; Planckian-locus list contains both exact points). Beat 1's
  "( 0.80 , 0.20 , 0.10 )" is an arbitrary example tuple, not a primary
  — correct as-is. No other wrong prints found. Rec. 2020 constants
  (0.708, 0.292)/(0.170, 0.797)/(0.131, 0.046) were accurate but are no
  longer drawn anywhere in the episode.
- **Durations preserved exactly** (subtitles/audio/script NOT
  regenerated; SRT mtimes unchanged, last cue still ends 177.433 s):
  seg/pseg durations identical per beat (28.000 / 26.167 / 28.533 /
  30.233 / 33.000 / 31.500 s); plain landscape = plain portrait =
  177.454362 s; with-intro 185.989388 s; with-intro-outro 191.989688 s
  — all bit-for-bit duration-identical to the original delivery.
- **Re-verification:** all 6 outputs ffprobe: audio channels == 2,
  dimensions 1280x720 / 720x1280 as expected. Volumedetect 20 s windows
  on with-intro-outro (both orientations): sting window −19.8 dB,
  narration windows −31.4…−32.7 dB, outro window −19.2 dB — no silent
  windows, identical to the original verification. Frame grabs viewed
  (`verify/land-beat4-transition.png`, `verify/land-beat4-hold.png`,
  `verify/port-beat4-transition.png`, `verify/port-beat4-hold.png`,
  grabbed at episode t = 88.2 s mid-transition and 91.2 s hold): both
  orientations print "G (0.21, 0.71)" and no Rec. 2020 triangle or
  label appears.
- Mac sync: DONE Nov 26 — Mac was online; make_clips.py, manifest.md,
  clips/beat4.mp4, out/seg/seg4.mp4, out/pseg/pseg4.mp4, all six out/
  episode renders, both title cards and the four verify/ beat-4 grabs
  written to /Users/fcoulombe/src/ColorScienceBook/episodes/ep5-color-space/
  with byte counts matching the VM files exactly (created clips/,
  verify/, out/seg/, out/pseg/ on the Mac — the earlier mirror had
  only out/'s top level).

## Known issues / visual imperfections
- Horseshoe fill is schematic (see above); locus outline, triangle
  vertices and white points are exact.
- Beat 5: the D50/D65 text labels sit close to the moving white marker
  and can briefly overlap it; the K readout on the right stays clear.
- Beat 4: during the 3.5–7.5 s transition the coordinate readout shows
  the interpolated (animating) green primary, settling at (0.21, 0.71).
- Portrait blurred-pad: the blurred fill is dark and abstract at diagram
  beats (mostly black with soft color washes) — by design, sharp visual
  is full-width at centre.
- Source quality: the manuscript section is solid and complete for all
  six beats (definitions + Wikipedia links per sub-topic); transfer
  function is intentionally compact here — Episode 6 goes deep.

## Doc addition (Nov 26, 2026)
The Google Doc's "Color Fundamental" tab gained a new section, "Remapping between color spaces is geometry" (Heading 2, after the Color Gamut / Primary Colors material, before "White Points"): remapping as a geometrical operation (point/volume, 3x3 matrix, gamut mapping) and the quantization cost of smaller-to-bigger gamut at fixed bit depth. Added at the user's request; the Ep5 episode script does not include it yet — candidate for a future content pass.

## Beat 5 added (Nov 26, 2026) — Remapping is geometry
At the user's request (companion to the new "Remapping between color
spaces is geometry" section added to the Google Doc's "Color Fundamental"
tab). Inserted as the new Beat 5, right after Beat 4 (Primaries: Adobe RGB
is bigger) — the gamut block (beats 2 + 4) is mid-episode, and the beat
needs two spaces of different sizes already established; Beat 6's
"Finally... Next time" close stays last. Old beats 5 (White points) and
6 (Transfer function) renumbered to 6 and 7 everywhere (script.md,
panels TITLES/NARR, subtitle lists, make_clips render indices, and the
audio-umbrella/ + clips/ + audio/ files renamed beat5->6, beat6->7).
- script.md: "## Beat 5 — Remapping is geometry" inserted (161 words;
  episode now ~629 words, 7 beats).
- Narration: audio-umbrella/beat5.mp3, Rueful Umbrella, 63.19 s raw
  (segment 68.69 s at atempo 0.92). Dragged-take check PASS: ~153 wpm in
  family with beats 1-6, no silence >= 1.2 s at -40 dB. No re-record.
- Visual: NO generated clip. Programmatic animated diagram rendered by
  make_beat5_diagram.py (PIL frames -> ffmpeg, 30 fps — the episode's
  legacy make_clips.py renders stay 15 fps, untouched): (A) the sRGB
  triangle draws in on the chromaticity horseshoe, a gold color point
  pulses inside; (B) the triangle + 12 vivid interior points morph into
  the Rec. 2020 triangle (stretched/rotated/sheared, "3x3 matrix"
  caption), a stray point outside the new volume flashes red, then
  slides to the nearest edge ("clipped back to the edge"); (C) an 8x8
  code-value grid stretches from the small square to a bigger one while
  the gold dashed outline of the small square stays behind ("only this
  much" of the codes), and a smooth gradient strip below quantizes into
  ~9 visible bands. Header "Remapping Is Geometry" in the episode's
  clip-header style (topic title only). Rendered at the full segment
  length (69.20 s incl. 0.5 s headroom) so the build never loops it.
  clips/beat5.mp4 (1280x720, 799,113 B), h264 30 fps. Portrait is
  derived (landscape card + panels frame) as for all Ep5 beats;
  panels.py gained a p_remap panel (both triangles + the two caption
  lines) at index 4.
- Wiring: build_umbrella.py NBEATS 6->7, BEAT_CLIP +7; panels.py
  TITLES/NARR + "Remapping is geometry" at index 4, PANELS_FN + p_remap,
  frame loop 6->7.
- Subtitles: make_subtitles.py beat-5 lists added in all 7 languages
  (10 sentences each, sentence-aligned; remapping terms: fr remapping,
  es remapeo, it rimappatura, pt remapeamento, zh 重映射, pa ਰੀਮੈਪਿੰਗ);
  seg_durs range and the beat-count assert moved to 7, lists inserted at
  index 4 to match the renumbering. Re-run: 45 cues per language (was
  35), segment durations [31.23, 28.57, 29.87, 33.57, 68.70, 36.83,
  35.93], total 264.70 s; script.<lang>.md regenerated.
- Verification (full VM build, build_umbrella.py): plain cuts 264.721 s
  landscape / 264.717 s portrait (was 196.121 s; +68.60 s = the new
  segment within per-segment rounding). Video vs audio duration within
  0.01 s both orientations; stereo 48 kHz; no silence >= 1.2 s in the
  beat-5 segment; frame grabs viewed (verify/remap-*.png): header chip,
  smaller-gamut phase, mid-morph with vivid carried points, stray point
  mid-clip at the edge, grid/banding phase, portrait card + panel +
  burned-in captions — all legible, no overlaps.
- Mac sync: DONE Nov 26 — all 19 changed/created inputs written
  byte-verified (script.md, build_umbrella.py, panels.py,
  make_subtitles.py, make_clips.py, make_beat5_diagram.py,
  audio-umbrella/beat5.mp3 + renamed beat6/beat7.mp3, clips/beat5.mp4 +
  renamed beat6/beat7.mp4, script.{fr,es,it,pt,zh,pa}.md, manifest.md).
  Local rebuild: python3 build_all.py ep5 (join_umbrella picks the new
  plain cuts up; intro cards unchanged).

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 44 on-screen strings (panels.py + make_clips.py + make_beat5_diagram.py); clips re-rendered; also fixed panels.py DISPLAY replace order so sentence-initial "s R G B" renders "sRGB" (was "s RGB") — English SRTs/scripts regenerated. Sources fixed only; plain cuts/joins rebuild via the local build_all.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=905 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-604, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 190.0° (accent lands at ~218.1° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (190°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 28, 2026 (manuscript-review fixes, owner-approved): (1) Beat 2 narration corrected, per files/doc-review/manuscript-review-2026-11-28.md. OLD: "Three coordinates are enough to locate any color the triangle contains." NEW: "Two coordinates are enough to locate any color the triangle contains: its x and y on the diagram." (A chromaticity point is fixed by two coordinates; the third is redundant, x+y+z=1.) (2) Owner ruling: the spectral locus is a SHOEHORN, not a horseshoe. Beat 3 title (panels.py TITLES + every script heading, all languages) is now "Spectral locus: the shoehorn"; narration now reads "That strange shoehorn shape is called the spectral locus." and "Every gamut triangle lives inside this shoehorn, and none can ever fill it." Changed: script.md, panels.py (TITLES + NARR beats 2–3), make_subtitles.py (fr/es/it/pt/zh/pa beats 2 and 3), make_beat5_diagram.py (comment). Beats 2 AND 3 RE-RECORDED with Rueful Umbrella (avocado_v2:vd2_somber_umbrella): beat 2 new 28.99 s vs old 26.28 s (+10%); beat 3 new 29.28 s vs old 27.48 s (+7%); ASR QC pass on both (clean heads, sentences complete, corrections audible verbatim). Old takes kept as audio-umbrella/beat2.mp3.bak / beat3.mp3.bak. Subtitles regenerated ONCE via make_subtitles.py after both fixes: EN SRT carries both corrections; zero live "horseshoe" remains in code, narration, titles or subtitles (the manifest entries above that say "horseshoe" are pre-ruling build history, preserved deliberately). Needs a clean rebuild (narration + panels changed).

- Nov 29, 2026 (PORTRAIT CONTENT PARITY — owner flag with screenshot: the portrait beat-3 page showed a second, dark outline locus + triangle diagram under the card that "doesn't seem to be part of the landscape version", with the burned caption on top of it): the portrait designed frames (panels.py) had grown their own below-card diagrams in a DIFFERENT visual treatment from the landscape clips — panels.py chroma() filled the locus with flat dark slate (38,42,52) and a white outline, oversized (top hidden behind the card, bottom running to y~960) so the MarginV-330 caption box (y~858-975) landed on the diagram and on the panel footer lines (y 950-1020) on EVERY beat. Sweep findings, per beat: (1) panel swatch row sat inside the caption zone; (2/3/4/6) slate-outline re-draws of the filled-locus diagrams + caption/footer collisions; (5) FACTUALLY WRONG diagram — panel showed sRGB + ADOBE triangles, but the landscape beat morphs sRGB -> Rec. 2020; (6) also missing the Planckian locus line the landscape draws; (7) NO diagram at all — a text-only OETF/EOTF/OOTF list duplicating the card's labels, its footer hidden behind the caption box. FIX at the source (panels.py only; no clip, audio, build or caption-system change): chroma() now pastes a filled spectral-locus raster rendered with make_clips.py's exact xy2rgb math (same LOCUS geometry), triangles/white points drawn on it as before; p_remap's second triangle is now REC 2020; p5 gained the Planckian polyline; p6 now draws the landscape's actual diagram — three mini transfer-curve panels (gamma 0.45 / 2.2 / 1.15, same notes) + the landscape footer "OOTF = OETF + EOTF — usually non-linear"; ALL below-card content is confined to y 548-848 (diagrams y 548-795, annotation slots y 802/830), clear of the caption box; p1's block re-laid inside the same zone (swatches y 784-840). Verified through the real build chain: test portrait segments built with build_umbrella.py's exact portrait filter graph from the unchanged landscape segs + regenerated frames/.ass — durations identical to the shipped psegs (31.233 / 31.533 / 31.833 / 33.574 / 68.700 / 36.835 / 35.933 s); before/after + side-by-side grabs in verify-portrait-fix/ (before/, after/, sbs/): every portrait page now shows the same filled diagram as its landscape counterpart, no caption touches diagram content, persistent title banner + MarginV-330 captions untouched. Series rule recorded in Context.md ("Portrait content parity"). Owner rebuild: clean_all + build_all ep5-color-space (clean REQUIRED — build_umbrella skips duration-matched cached segments, and only the portrait frame images changed).

- Nov 28, 2026 (beat 1 opening rebuilt — owner direction via the main chat: "the first sequence of ep5 sucks... show how a color space grabs a section of the spectral locus... not just some flickering colors"): beat 1's visual replaced at the source. OLD: make_clips.py b1 page (COLOR MODEL tuple + Device A/B swatches whose colours drifted toward each other), a 10 s 15 fps clip looped ~3x across the 31.23 s segment — the drift replaying was the flicker. NEW: make_beat1_grab.py (beat-5 pattern: PIL frames -> ffmpeg, 30 fps, FULL segment length 31.73 s = narration/atempo + 0.5 s headroom, so loop_fc takes its passthrough path and nothing loops). Story, timed to ASR word onsets (faster-whisper small.en; segment = raw/0.92): (A) 0-11.8 the spectral locus traces in wavelength by wavelength (edge in spectral colours, wavelength readout on the rail — LOCUS/WL/SRGB/D65 geometry identical to beats 2-3), the interior blooms in behind the pen, the line of purples closes the shape at 8.6; the tuple "( 0.80 , 0.20 , 0.10 ) — Numbers only" fades in on "tuple" (seg 4.07). (B) 11.8-22.7 THE GRAB: the sRGB triangle draws in on "A color space pins that model down" (seg 11.85), corners land + R/G/B labels on "primaries" (15.98), D65 white point + label on "the exact white" (17.52), and on "so the same numbers mean the same color" (18.26) the field outside the triangle dims toward grey while the inside stays vivid; on "on a real device" (20.52) a second, smaller gold triangle (0.20,0.70)/(0.11,0.50)/(0.25,0.47) grabs its own smaller section in the cyan-green. (C) 23.4-end: 0.8 s crossfade to the definition page (the old page's content restaged static, sentence case, NO colour drift) and a strip of six printed swatch cards (name + number each) draws in staggered on "A book of printed swatches" (25.78). Narration UNTOUCHED, order unchanged — beats 2-3 now land as the explanation of the opening. Both orientations: clips/beat1.mp4 (1280x720) + clips/portrait/beat1.mp4 (720x1280 native restage, locus fit to the portrait width, content staged y~185-843, clear of the banner and caption zones). NOTE: ep5's build_umbrella still derives the shipped portrait from the landscape segment (672x378 card in the panels.py frame, as for all Ep5 beats) — the native portrait clip is rendered and staged should the build take it; the derived portrait was verified through the real build too. make_clips.py: the render(1,...) line is commented out with a pointer here so the flicker page can't be regenerated over the new clip (b1 function kept for reference). Old clip kept as clips/beat1-loop.bak.mp4 (md5-identical to the previous clips/beat1.mp4). Verified on the VM through the real build (build_umbrella.py): seg1 = pseg1 = 31.233 s (unchanged), plains 269.64/269.65 s (the +4.9 s vs the Nov 26 total is the Nov 28 beat-2/3 re-records, not this change); frame grabs in verify-b1grab/ (clip: land-3.0 mid-trace, land-10.5 settled field, land-19.0 grab, land-22.3 both grabs settled, land-26.5 swatch draw-in, port-3.0/19.0/22.3/30.0; built segments: seg1-19.0, seg1-26.5, pseg1-19.0, pseg1-30.0). Needs a clean rebuild (clip changed).

- Nov 29, 2026 (BEAT 2 = PILOT A WIRED INTO PRODUCTION — owner watched both A/B pilots and chose A: "a was cooler"): beat 2's visual is now the photo pixel-cloud. The pilot renderer (pilot-ab/render_pilots.py) was integrated into make_clips.py as render_beat2() with the pilot staging and ASR timings preserved exactly (pilot-ab/asr-onsets.json): the market photo fades in (0.7-2.4 s), its ~11,000 pixels — read as a wide-gamut Rec. 2020 image, the standard construction since an sRGB photo's pixels cannot fall outside the sRGB triangle — stream from the photo onto the filled spectral locus at their true chromaticities (5.28-15.9 s), the sRGB triangle draws (10.50-12.94), a mix point + R/G/B bars show a colour as three numbers (16.70-20.96), at "Every point outside" (20.96) the triangle's interior veils down while the 5,871 outside dots light up in their own colours (5,129 dots fall inside), probe point x = 0.38 / y = 0.36 at 25.72, axis readouts 29.15 / 29.70. The old b2() "two overlapping triangles" loop page is retired in place (kept as reference, same pattern as beat 1). The photo asset moved to stills/photo-market.png (byte-identical copy; pilot-ab/ untouched as the A/B record). Clips re-rendered full-length true 30 fps from the integrated source: clips/beat2.mp4 + clips/portrait/beat2.mp4, 963 frames / 32.10 s each (segment 31.513 s + 0.5 s headroom, so loop_fc passes through — nothing loops). The portrait clip is a native 720x1280 restage (photo top, stream downward, headline in the vacated zone); the shipped portrait still derives from the landscape segment via panels.py, as for all Ep5 beats. panels.py TWEAK (parity rule): the beat-2 below-card panel now mirrors the clip's settled end state — chroma() gained a cloud stamp (same Rec. 2020 read of the photo, subsample <= 4,000 dots, inside dimmed / outside lit) and p2 draws the gold probe at (0.38, 0.36) with dashed axis lines; footer keeps "Inside = reproducible - outside = out of reach" and gains "Probe point: x = 0.38 - y = 0.36". Only panels/beat2.png changed (all other panels byte-identical). Pilot B (the rotating 3D xyY solid for beat 3) was NOT adopted; both pilots remain in pilot-ab/ as built. Verified through the real build chain on the VM (build_umbrella.py's exact functions on test copies): seg2 = 31.513 s and pseg2 = 31.533 s — identical to the shipped production segments; frame grabs in verify-b2cloud/ (production test seg at 11 / 22.5 / 30 s match the pilot segment frame-for-frame; portrait test seg shows the card state mirrored by the new panel, persistent "Color Gamut" banner + MarginV-330 captions intact). Owner rebuild: clean_all + build_all ep5-color-space — clean REQUIRED (build_umbrella skips duration-matched cached segments, and the new clip is duration-matched by design).

- Nov 29, 2026 (BEAT 3 LOCUS RULING + EPISODE-WIDE TITLE FIT — owner, minutes after the episode's first launch, with a screenshot: "When talking about the spectral locus, don't draw a triangle inside it. It has nothing to do with the spectral locus and it's confusing." The launch was taken down): (1) TRIANGLE REMOVED at the source — make_clips.py b3() no longer calls draw_tri(SRGB) (was drawn from clip t>5.5); panels.py p3() now calls chroma() with NO triangles argument (footer "All visible colors — no triangle fills it" kept as words). Beats 2 and 5 keep their triangles (p2 / p_remap untouched; chroma() itself untouched). NARRATION UNTOUCHED: the closing sentence "Every gamut triangle lives inside this shoehorn, and none can ever fill it" is the gamut transition — the words stay and the locus now holds the frame for the whole beat (new visual standards 15/16 in Context.md). (2) LANDSCAPE NIT in the same pass: the closing on-screen line "Every gamut lives inside — none fills it" ran 590 px from x=760 and overflowed the 1280 frame — now two lines at the same anchor ("Every gamut lives inside —" / "none fills it", ends at x=1170). (3) TITLE FIT, episode-wide at the renderer (owner: the clipping is in EVERY chapter): the published portrait banner ink actually sat INSIDE the 720 frame (beat 3 title x 27..620) — social players scale 720x1280 to fill taller phone screens and crop ~9% (~65 px) per side, so edge-to-edge ink reads as clipped; worst case was beat 6's title reaching x=694 under the old W-48 fit. panels.py base() now draws masthead / episode line / beat title from SAFE_X=72 through one _fit() mechanism (font steps down from its nominal size, floor 18, until the text fits SAFE_W=576) — every beat title's ink verified in the BUILT portrait segments within x 72..648 (worst: beat 6 at 73..643, beat 3 at 75..636; masthead 73..583 on all beats). Landscape headers audited in the built segments too: all ink within x 36..633 of 1280, no change needed. (4) VERIFIED through the real build chain (full build_umbrella.py test build): seg3 = pseg3 = 31.833 s (unchanged), plains 269.65 / 269.67 s; frame grabs in verify-b3locus/ (seg3 at 27 s = bare locus + two-line closing text on screen; pseg3 at 27/31 s = fitted banner, triangle-free card AND panel, captions intact; per-beat title/header grabs). Series checks (report only): Ep4 beat 3 traces the locus with NO triangle, Ep8 draws triangles only where gamuts are the subject — both clear; series portrait-title audit in the worker report (no hard clips anywhere; closest to the crop zone after Ep5: Ep4's "LMS at work — chromatic adaptation" centred header at 48 px margins, Ep1's three long fit-headers at 53–62 px). Owner rebuild: clean_all + build_all ep5-color-space — clean REQUIRED (durations unchanged, cached segments would be reused). Relaunch only after that rebuild.

- Nov 29, 2026 (ACCOMPANIMENT SEQUENCES, beats 3/6/7 — owner: "content is awesome but the videos are less than impressive — instead of looping the current sequences over and over, accompany them with cooler sequences"; pattern = Ep4 beat 3: footage -> diagram, 0.8 s crossfades, ONE continuous full-length segment, no loop restarts). All staging keyed to ASR word onsets (faster-whisper small.en on the episode's own narration; segment seconds = raw / 0.92). Segment durations UNCHANGED: seg3 = pseg3 = 31.833 s, seg6 = pseg6 = 36.835 s, seg7 = pseg7 = 35.933 s; plains 269.64 / 269.65 s. Old render(3/6/7) dispatch lines retired in place in make_clips.py (b3/b5/b6 kept as reference); new renderers render_beat3/6/7 stream true 30 fps via the house _stream2 pattern. (1) BEAT 3 — Ep4's generated 1931 XYZ-mapping footage REUSED (copied, not regenerated, into gen/: media-generation-ep4-beat3-lab-0-*.mp4 + media-generation-ep4-beat3-plotting-0-*.mp4, both 1280x720 24 fps native 10.0 s; make_clips.py _ensure_gen() self-heals the copies from ep4's gen/): header over lab 0-3.2 s, LAB 0-9.2, crossfade 9.2-10.0, PLOTTING 10.0-14.17 ("plotted on a flat diagram" 11.98), crossfade centred on "The curved edge" (14.57), then the triangle-free locus diagram: edge traces 14.97-18.97 with the nm readout travelling ("pure spectral light, one wavelength at a time"), purple line draws on "The straight edge closes the shape" (20.39), closing lines from 25.13 — words only, NO triangle (the Nov 29 ruling holds in clip AND panel). (2) BEAT 6 — NEW programmatic black-body sequence (generation not used: the glow had to be physically honest): diagram A 0-9.7 (Planckian line draws in, static sRGB triangle, white point resting at D65 — the old D50<->D65 oscillation is gone), crossfade 9.7-10.5, a dark metal slug on a grate heats 900 -> 6500 K arriving exactly on the spoken "6500" (13.50) with label "D65 - daylight", holds, eases to 5000 K on the spoken "5000" (18.35) with "D50 - warmer"; glow colour AND body colour are computed from real Planckian chromaticities (standard CIE xy table, log-T interpolation) through the episode's own xy2rgb, readout in white; crossfade 20.5-21.3, then the point travels the episode's own Planckian polyline 1800 -> 10000 K (21.3-25.3, readout + glow disc "a black body, heated"), settles to D65 by 26.85, D labels/texts return, "Wrong white -> wrong colors" (red) lands on its narration at 34.74. (3) BEAT 7 — NEW programmatic sensor sequence: curve panels A 0-6.93 (frames stagger in, OETF traces on "How light becomes a signal"), crossfade 6.93-7.73, then six pixel wells: photons rain in proportion to a fixed brightness profile, electrons accumulate as blue dots + charge fill, a readout sweep (seg 12.23-14.03, on "turns scene light into a picture signal") reveals each well's byte value in decimal + binary (242/178/115/204/76/140) while an ADC staircase quantizes beside them ("picture signal / charge -> code"); crossfade 16.7-17.5, panels C: EOTF traces 19.3-21.7, OOTF 25.3-28.9, footer "OOTF = OETF + EOTF — usually non-linear" in at 29.26 on "usually non-linear". PANELS (portrait parity): only beat3/beat6/beat7 panel PNGs changed (beats 1/2/4/5 byte-identical) — p3 footer 1 is now "Plotted from matching experiments in 1931" (the ruling line moved to footer 2, unchanged); the beat-6 panel (panels/beat6.png = beat 6's page, file p5) gained a black-body legend in its free zone (glow dots in true Planckian colours at 1800/5000/10000 K); the beat-7 panel's OETF note is now "Camera: light -> charge -> bytes". panels.py stays PIL+numpy+stdlib (Mac-safe); the SAFE_X/_fit title mechanism untouched. FRAME-RATE VERIFICATION (owner requirement — true ~30 fps, not 10/15): consecutive-frame MD5 (framemd5) on the BUILT landscape segments shows ZERO pixel-identical consecutive pairs in every motion window (beat 3 trace 15.2-18.8 s: 0/107; beat 6 slug heating 10.7-13.4 s: 0/80 and Planckian travel 21.5-25.1 s: 0/107; beat 7 sensor fill 8.4-12 s: 0/107 and EOTF trace: 0/59) — the programmatic sequences are true unique-frame 30 fps. The reused lab footage is 24 fps NATIVE, extracted at fps=30 exactly as Ep4's pipeline did (NO 15 fps extraction, NO frame-doubling anywhere): a near-duplicate analysis (mean abs frame diff < 0.25) of the built seg3 lab window finds 18.8% near-identical pairs — precisely the 6-in-30 pattern of a standard 24->30 conform, i.e. effective motion = the source's native 24 fps, not 15. Verified through the real build chain (full build_umbrella.py on the VM); 18 frame grabs from the built segments, both orientations, in verify-b367sequences/ (lab, plotting, trace mid-flight, triangle-free closing; slug at 6500 K and 5000 K, travel at 4820 K, wrong-white; sensor fill, byte readout + staircase, panels C; portrait cards show the same segments with the updated panels below). Owner rebuild: clean_all + build_all ep5-color-space — clean REQUIRED (durations unchanged, cached segments would be reused); this ONE rebuild also carries the pending beat-3 triangle/title fix from earlier today. Relaunch only after that rebuild, on the owner's go.

- Nov 30, 2026 (French dub recorded — Savvy Trinket): full Ep5 French dub recorded with Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k), the owner's French voice pick (Nov 27, 2026; see ep1-intro/dub-fr/casting-fr.md), replicating the Ep1 dub-fr pipeline end to end. Spoken script in dub-fr/spoken-script.fr.md (adapted from script.fr.md: acronyms as spaced letter names — "R G B", "s R G B", "O E T F", "E O T F", "O O T F"; em dashes to colons/commas; illuminant names in words — "D soixante-cinq", "D cinquante"; all other numbers already in words in the source), per-beat texts in dub-fr/texts/, raw takes in dub-fr/raw/, atempo fits in dub-fr/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-fr/fitted/. QC: faster-whisper (small, fr) sentence-exact on all 7 beats (beat 5's matrix/bit values and beat 6's 6500/5000 kelvins verified value by value; no repetition loop in the long beat 5), no silences >1.2 s, exact voice ID on every take. Tempo fits (FR raw / EN raw): beat1 1.008, beat2 1.007, beat3 0.953, beat4 0.983, beat5 1.021, beat6 1.066, beat7 0.989 — all inside the ~0.95–1.15 comfort band; fitted durations match the English audio-umbrella files within 15 ms. Studio track: dub-fr/ep5-color-space-french-audio-track.m4a (AAC 128k, 48 kHz stereo, language fra), assembled to the published English final's structure — the final's own sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.1 s tail — 286.633 s, exactly the published (relaunched Nov 29) final's duration; integrated −15.94 LUFS incl. sting, spot ASR confirms beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Spanish dub recorded — Determined Lighthouse): full Ep5 Spanish dub recorded with Determined Lighthouse (avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k), the owner's Spanish voice pick (Nov 29, 2026; see ep1-intro/dub-es/casting-es.md), replicating the Ep1 dub-es pipeline end to end. Spoken script in dub-es/spoken-script.es.md (adapted from script.es.md: acronyms as spaced letter names — "R G B", "S R G B" for sRGB per the Ep1 pilot, "O E T F", "E O T F", "O O T F"; D65 / D50 spoken as "D sesenta y cinco" / "D cincuenta", mirroring the English "D sixty five"; numbers already in words; neutral tú register as in the source), per-beat texts in dub-es/texts/, raw takes in dub-es/raw/, atempo fits in dub-es/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-es/fitted/. QC: faster-whisper (small, es) sentence-exact on all 7 beats (beat 6's D65/D50 kelvin values and beat 7's OETF/EOTF/OOTF verified; the long beat 5 complete in one take), no silences >1.0 s, exact voice ID on every take, no false starts or repeats. Tempo fits (ES raw / EN raw): beat1 1.105, beat2 0.983, beat3 0.920, beat4 0.966, beat5 1.005, beat6 1.110, beat7 0.986 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 15 ms. Studio track: dub-es/ep5-color-space-spanish-audio-track.m4a (AAC 128k, 48 kHz stereo, language spa), assembled to the published (Nov 29, 2026 relaunched) English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent ~7 s tail — 286.633 s, exactly the published final's duration; integrated −15.98 LUFS incl. sting, narration windows −18.4…−19.0 dB mean volume, spot ASR confirms beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Italian dub recorded — Affectionate Suitcase): full Ep5 Italian dub recorded with Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), the owner's delegated Italian voice pick (Nov 30, 2026; audition #1 — see ep1-intro/dub-it/casting-it.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-it/spoken-script.it.md (adapted from script.it.md: acronyms as spaced letter names; em dashes to colons/commas; "R G B", "S R G B", "O E T F", "E O T F", "O O T F" spaced; D65 / D50 spoken as "D sessantacinque" / "D cinquanta"; all other numbers already in words in the source), per-beat texts in dub-it/texts/, raw takes in dub-it/raw/, atempo fits in dub-it/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-it/fitted/. Studio track assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent tail. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
 QC: faster-whisper (small, it) sentence-exact on all 7 beats (beat 5's matrix/bit values and beat 6's 6500/5000 kelvins verified), no silences >0.9 s, exact voice ID on every take. Tempo fits (IT raw / EN raw): beat1 1.109, beat2 1.072, beat3 0.953, beat4 1.055, beat5 1.019, beat6 0.990, beat7 1.099 — all inside the 0.85–1.15 comfort band, no retakes needed. Studio track: dub-it/ep5-color-space-italian-audio-track.m4a (AAC 128k, 48 kHz stereo, language ita) — 286.633 s, exactly the published (relaunched Nov 29) final's duration; integrated −15.96 LUFS incl. sting, spot ASR confirms beat 5 in its window.

- Nov 30, 2026 (Portuguese dub recorded — Adoring Flower): full Ep5 Portuguese dub recorded with Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k), the delegated Portuguese voice pick (Nov 30, 2026; audition #6 — the only candidate whose audition fit, 0.947, sat inside the comfort band, while the entire male bench fit 1.164–1.323; see ep1-intro/dub-pt/casting-pt.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-pt/spoken-script.pt.md (adapted from script.pt.md: acronyms as spaced letter names — "R G B", "S R G B", "O E T F", "E O T F", "O O T F"; D65 / D50 spoken as "D sessenta e cinco" / "D cinquenta"; em dashes to colons/commas; all other numbers already in words in the source), per-beat texts in dub-pt/texts/, raw takes in dub-pt/raw/, atempo fits in dub-pt/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-pt/fitted/. QC: faster-whisper (small, pt) sentence-exact on all 7 beats (beat 6's D65/D50 kelvin values 6.500/5.000 verified value-exact; the long beat 5 complete in one take, no repetition loop), no silences >0.88 s, exact voice ID on every take. Tempo fits (PT raw / EN raw): beat1 1.090, beat2 1.010, beat3 0.863, beat4 1.092, beat5 1.146, beat6 0.963, beat7 0.943 — all inside the 0.85–1.15 comfort band, no speed rescues needed. Studio track: dub-pt/ep5-color-space-portuguese-audio-track.m4a (AAC 128k, 48 kHz stereo, language por), assembled to the published (Nov 29, 2026 relaunched) English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.1 s tail — 286.633 s, exactly the published final's duration; 4,517,034 B; integrated −15.96 LUFS incl. sting, spot ASR confirms beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Chinese dub recorded — Deliberate Pillar): full Ep5 Chinese (Simplified, Mandarin) dub recorded with Deliberate Pillar (avocado_v2:vd2_exacting_pillar), the delegated Chinese voice pick (Nov 30, 2026; see ep1-intro/dub-zh/casting-zh.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-zh/spoken-script.zh.md (adapted from script.zh.md: Simplified Chinese used as written — Latin tokens stay as Latin tokens, "RGB", "sRGB", "Adobe RGB", "D65", "D50", "OETF", "EOTF", "OOTF"; NO spaced-letter respelling, unlike FR/ES; numbers in words as in the source), per-beat texts in dub-zh/texts/, raw takes in dub-zh/raw/, atempo fits in dub-zh/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-zh/fitted/. One rescue: in the long beat 5, group 2 derailed into an English repetition loop at "矩阵" — a choke word for this voice at most speeds (standalone takes render it as English gibberish) — and the group was rebuilt from ASR-verified fragments, with "三乘三的矩阵。" clean at TTS speed 85 (pieces in raw/beat5-groups/fix/, derailed take kept as raw/beat5-groups/g2-derailed.bak.mp3). QC: faster-whisper (small, zh) sentence-exact on all 7 beats after repair (verification note appended to dub-zh/asr-raw.log; beat 5's 256 steps / 16-bit and beat 6's D65 6500 K / D50 5000 K verified value by value), no silences >1.4 s in the final raws, exact voice ID on every take. Tempo fits (ZH raw / EN raw): beat1 1.004, beat2 1.084, beat3 1.098, beat4 1.080, beat5 1.103, beat6 1.112, beat7 1.030 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 15 ms. Studio track: dub-zh/ep5-color-space-chinese-audio-track.m4a (AAC 128k, 48 kHz stereo, language zho), assembled to the published (Nov 29, 2026 relaunched) English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.5 s tail — 286.633 s, exactly the published final's duration; 4,507,033 B; integrated −15.94 LUFS incl. sting, spot ASR confirms the repaired beat-5 passage ("这个移动是一个三乘三的矩阵") in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Dec 2, 2026 (Portuguese split into two tracks — owner decision): Portuguese is now TWO separate subtitle/script tracks, pt-BR and pt-PT. Audit of this episode's existing Portuguese: BRAZILIAN (você address, gerund progressives, "tela"/"arquivo"). The existing files were renamed script.pt-br.md and subtitles/ep5-color-space.pt-br.srt; a new European variant was created by register adaptation (sentence segmentation and SRT cue timestamps preserved exactly): script.pt-pt.md (45 sentences) and subtitles/ep5-color-space.pt-pt.srt (71 cues), plus a Studio-timing staged copy at ~/workspace/translation-rollout/subtitles/ep5-pt-pt.srt, ready to upload as "Portuguese (Portugal)". Pipeline updated: make_subtitles.py now carries PT_BR + PT_PT, and join_umbrella.py embeds 8 mov_text streams (en/es/fr/it/pa/pt-br/pt-pt/zh) in future builds. Dubs unchanged (the published Portuguese dub is the Brazilian text).

- Dec 2, 2026 (European Portuguese dub recorded — Adoring Flower): pt-PT counterpart of the Nov 30 Portuguese dub, recorded from script.pt-pt.md through the new dub-pt-pt/ folder (spoken-script.pt-pt.md, texts/, raw/, fitted/, assemble.py — same pipeline as dub-pt). All beats inside the 0.85–1.15 tempo band; assembled Studio track dub-pt-pt/ep5-color-space-portuguese-portugal-audio-track.m4a matches the published final duration exactly. ASR QC (faster-whisper small, pt) confirms the European text throughout. Staged for the YouTube Studio upload (Portuguese (Portugal) audio track) in ~/workspace/translation-rollout/pt-pt-studio/ — NOT uploaded yet.

- Dec 6, 2026 (TERMINOLOGY RESTRUCTURE — chromaticity diagram vs spectral locus; owner-approved, REPUBLISH to follow his review): the published cut's beat 3 called the whole CIE chromaticity diagram "the spectral locus". Audit of every locus usage in the episode found the mislabel in: panels.py NARR[2] + script.md beat 3 (narration), panels.py TITLES[2] ("Spectral locus: the shoehorn"), the landscape header "Spectral Locus", the diagram footer "Spectral locus = ALL colors humans can see", the beat-1 landscape grab's header, and chapters.md ("1:12 Spectral Locus"). Beat 1's NARRATION never spoke the mislabel (only the diagram is its visual subject), so only beat 3 was re-recorded. Beat 3 restructured per the owner's direction: the diagram introduced first as the map of all visible colors (x/y coordinates, shoehorn shape), then the curved edge traced and named the spectral locus (pure spectral light, one wavelength at a time, nm readout kept), then the straight edge named the line of purples; closing kept ("every gamut triangle lives inside this shoehorn"). New EN narration (86 words): "Now meet the map underneath every gamut: the chromaticity diagram. Every color a human eye can see has a place on it, fixed by two coordinates: its x and its y. Plot them all, and they fill that strange shoehorn shape. Its curved edge is the spectral locus: pure spectral light, one wavelength at a time. The straight edge is the line of purples: the two ends mixed, which no single wavelength can make. Every gamut triangle lives inside this shoehorn, and none can ever fill it." Re-recorded with Rueful Umbrella via the direct TTS route (umbrella_record.py's archive assertion blocks: audio/ holds only 6 Helio takes, beat5 missing): new raw take 33.88 s (old 29.28 s), segment 31.83 → 36.83 s; the pre-restructure take is backed up as audio-umbrella/beat3-pre-chromaticity.bak.mp3 and the old clip as clips/beat3-pre-chromaticity.bak.mp4. Visuals restructured to match: diagram-as-map phase first (x → / y ↑ axis labels, footer "The chromaticity diagram: every color humans can see"), trace window re-centred on the locus sentence with the label block "The spectral locus / Pure spectral light, one wavelength at a time", purple line + "The line of purples" label on the next sentence; header + portrait banner now "The Chromaticity Diagram" / "The chromaticity diagram"; the portrait panel gained "Curved edge: spectral locus" / "Straight edge: line of purples" labels in its left free zone; NO gamut triangle anywhere in the beat (Nov 29 rule kept). Frames verified from both finals (verify-terminology/: header, map phase, trace at 520 nm, line-of-purples phase, portrait closing). All six dub folders re-recorded beat 3 from the restructured translations and rebuilt their full tracks to the new final: fr Savvy Trinket (atempo 1.124), es Determined Lighthouse (1.057), it Affectionate Suitcase (1.227), pt Adoring Flower (0.967), pt-PT Adoring Flower (0.927), zh Deliberate Pillar (1.063) — every track exactly 291.633 s at ≈ −16 LUFS. VM rebuild (owner's Dec 6 overnight override — VM finals are the deliverables): SUMMARY OK; segments 31.23 / 31.51 / 36.83 / 33.57 / 68.70 / 36.84 / 35.93 s; finals landscape 291.63 s / portrait 291.67 s (were 286.63 / 286.70). Subtitles regenerated: en 82 · fr 76 · es 72 · it 72 · pt-br 72 · pt-pt 72 · zh 56 · pa 67 · hi 71 cues (hi was 69; the Hindi SRT was regenerated from script.hi.md with the episode-standard word-share timing — the Nov 30 Hindi track's beat 2 was found timed against the pre-fix segment length, leaving a ~2.9 s dead gap, now fixed). Studio SRTs regenerated for all 9 languages (ep5-color-space.<lang>.studio.srt; the legacy color-space.en.studio.srt refreshed in place). chapters.md updated (1:12 The Chromaticity Diagram; later marks shifted +5 s). NOTE: the beat's on-screen title deviates from the manuscript-name rule by the owner's explicit direction — the manuscript section is titled "Spectral Locus"; source.md's "## Spectral Locus" heading mirrors the manuscript and is FLAGGED for the owner's separate Doc decision (not edited). The series terminology rule is now stated in Context.md (diagram = chromaticity diagram; locus = its curved boundary only; line of purples = the straight edge; the Nov 29 no-triangle rule restated precisely). The LinkedIn catch-up job for Ep5 (Dec 10) was updated to post from the NEW portrait cut and to hold if the republish hasn't happened. Publishing checklist carries the REPUBLISH PENDING note with the full surgery list; the live upload (r8xCzuLqNQs) and Reel are still the OLD cut until the owner reviews.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 16 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
