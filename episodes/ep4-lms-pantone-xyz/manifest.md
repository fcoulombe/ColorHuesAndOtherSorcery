# Episode 4 — What is a Color Model? LMS, Pantones, LUV, XYZ — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py` (diagram stills → clips), then
`python3 build.py` to rebuild every output into `out/`, then
`python3 make_subtitles.py` for the subtitle tracks.

## Inputs
- `source.md` — verbatim manuscript section from the author's Google Doc
  ("Color Fundamental" tab: LMS, CIE 1931 XYZ, Pantone). Do not edit.
- `script.md` — English narration per beat (478 words, 6 beats), paraphrased
  from source.md. The Doc has no separate LUV section; CIELUV/CIELAB are
  covered inside Beat 4, where the source itself raises them.
- `script.fr.md` / `script.es.md` / `script.it.md` / `script.pt.md` /
  `script.zh.md` / `script.pa.md` — sentence-aligned 1:1 translations of
  the English narration (same sentences, same order, same beats), using
  files/i18n/glossary.md renderings for core terms (color model, color
  space, screen). Each carries the header "Machine draft — native review
  recommended before publishing." Punjabi has no TTS by design — its
  subtitle track is the primary localization; technical terms are kept as
  English loanwords (LMS, XYZ, CIE, Pantone) per the glossary notes.
- `clips/beatN.mp4` — one 1280x720, 10 s visual per beat, ALL text-free.
  Beat → clip assignment is the identity mapping (beatN narration over
  clips/beatN.mp4). Methods:
  - beat1 (programmatic): PIL cone-sensitivity curves (L/M/S gaussians over
    a spectrum strip) drawn by `diagrams.py`, slow zoompan via ffmpeg.
  - beat2 (generated): "A white sheet of paper on a table in a quiet room
    while the lighting slowly shifts from warm orange lamplight to cool
    blue daylight and back, the paper keeps looking white the whole time,
    a calm demonstration of chromatic adaptation, slow and still, no
    people, no text, no letters, no numbers" (media.generate_video;
    original in `gen/`).
  - beat3 (programmatic): CIE 1931 chromaticity diagram — real spectral
    locus xy coordinates (brief-supplied), fill computed xy → XYZ → sRGB.
  - beat4 (programmatic): same diagram with the two-color mixing line,
    endpoints and midpoint marked; slow zoom-out.
  - beat5 (programmatic): Pantone-style swatch fan deck drawn with PIL
    (cards fanned around a bottom pivot bolt, white label tabs, no text).
  - beat6 (generated): "A beam of white light passing through a glass
    prism in a dark space, fanning out into a smooth rainbow spectrum of
    colors on the other side, slow gentle drift, cinematic and clean, no
    people, no text, no letters, no numbers" (media.generate_video;
    original in `gen/`).
  - `make_clips.py` regenerates beats 1/3/4/5 from `diagrams.py` and
    copies beats 2/6 from `gen/`. Generated clips are archived because
    re-generating from a prompt will not produce identical clips.
  - text-baked: no (all six clips are text-free; the L/M/S peak labels in
    beat 1 are single letters that are part of the diagram's data, not
    language — flagged here for completeness).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `tts speak --voice avocado_v2:MAI_03`. Regenerable from
  script.md; archived because voice renders vary slightly.
- Series assets (shared, two levels up in `../../episode/`): sting MP4s
  (48k stereo versions used for joins), cover `../../cover-page-image.png`.

## Build (build.py)
1. Per beat: loop the clip to the narration length, slow narration
   (atempo 0.92), replace clip audio → `out/seg/segN.mp4` (1280x720,
   stereo 48 kHz). Segment durations saved to `out/seg_durs.json`.
2. Concat → `out/ep4-lms-pantone-xyz-episode-landscape.mp4` (plain).
3. Portrait: per-beat designed frames (720x1280: header, clip card, panel,
   captions) drawn by `panels.py` into `panels/`, composited in ffmpeg →
   `out/ep4-lms-pantone-xyz-episode-portrait-native.mp4`.
4. Title card (2.5 s, silent stereo 48k) generated per orientation;
   sting + title + episode → `-with-intro.mp4`; + outro sting →
   `-with-intro-outro.mp4`, for both orientations (stream-copy concat of
   48 kHz stereo parts only).

## Panels (one idea per beat)
1. Cone sensitivity curves (diagrams.py) + "three cone types — three numbers".
2. Two rooms, warm light vs cool light, the same white paper in both +
   "the eye rescales the cones".
3. Chromaticity diagram + "every visible color = three numbers".
4. Chromaticity diagram with mixing line + "steps in XYZ are not equal
   to the eye".
5. Swatch grid (color chips, blank label tabs — numbers as pure
   rectangles, no text) + "2,161 colors (2019) — one ink formula each".
6. Three philosophy cards: EYE/LMS, MATH/XYZ, INK/PANTONE.

## Subtitles (make_subtitles.py)
Sentence-level SRTs, word-share timing inside each beat (character-share
for zh), beat offsets from `out/seg_durs.json`, timed against the plain
episode. 34 cues in every language, per-beat counts [5, 7, 6, 5, 6, 5]:
- `subtitles/ep4-lms-pantone-xyz.en.srt`
- `subtitles/ep4-lms-pantone-xyz.fr.srt`
- `subtitles/ep4-lms-pantone-xyz.es.srt`
- `subtitles/ep4-lms-pantone-xyz.it.srt`
- `subtitles/ep4-lms-pantone-xyz.pt.srt`
- `subtitles/ep4-lms-pantone-xyz.zh.srt`
- `subtitles/ep4-lms-pantone-xyz.pa.srt`

## Known issues
- The xy→sRGB fill of the chromaticity diagram shows the usual gamut-clip
  crease lines radiating from the white region; the horseshoe outline is
  the true spectral locus.
- Cone curves are smooth Gaussian approximations of the real cone
  fundamentals (peaks at ~445/535/565 nm), not tabulated Stockman–Sharpe
  data.
- Build note: a first build attempt failed at the landscape stream-copy
  concat (ffmpeg exit 183) while a duplicate build process was writing
  the same segments; re-running build.py cleanly resolved it. Do not run
  two builds concurrently in this folder.

## Audit + visual rework (Nov 26)

Completed Nov 26 by a completion worker: the rework code (anim.py,
make_clips.py, make_portrait_clips.py, build.py) had been written by an
earlier worker who died mid-rebuild — beat 1's landscape clip and 80/150
beat-2 overlay frames existed, everything in out/ was still the original
Nov 25 build. This pass finished the code fixes, rebuilt all 12 clips,
rebuilt all 6 outputs, and re-verified. Script, audio and subtitles are
unchanged; plain duration is unchanged at 181.15 s.

### Per-beat outcome

| Beat | Outcome | What it is now |
|---|---|---|
| 1 LMS cones | Reworked | Cone curves trace progressively (3 s), then a wavelength marker travels the spectrum with live L/M/S value bars + nm readout. No zoompan. |
| 2 Adaptation | Kept gen clip + new overlays | Generated warm/cool room clip kept; programmatic LMS balance bars shift with the light ("paper stays white"). Second half (t≥5 s of each loop): color-blindness panel — defective cone greyed/crossed for protanopia/deuteranopia/tritanopia with simulated deficient palettes, labelled. |
| 3 CIE XYZ | Reworked | Chromaticity horseshoe with clean max-channel-normalised fill (no gamut-clip creases); locus traces progressively with live wavelength + (x, y) readout and "EST. 1931"; white point (D65), Y/X/Z roles and "every visible color = three numbers" follow. |
| 4 Mixing + flaw | Reworked | Mixing line animates with a sliding mixture marker and A/B proportion readouts; second half: non-uniformity patch row (equal XYZ steps, unequal perceived bars) with "fix: CIELUV / CIELAB" labels. |
| 5 Pantone | Reworked | Swatches reveal sequentially while a counter climbs to "2,161 colors (2019) — one ink formula each". |
| 6 Recap | Replaced | No longer the bare prism clip: three labelled cards appear in narration order over it — EYE — LMS (cone curves), MATH — XYZ (horseshoe), INK — PANTONE (swatch fan). |

Topic headers (~2.9 s) open every beat in both orientations. Portrait is
the titles format: episode title card, per-beat topic header briefly,
then the native 720x1280 visual fills the frame — no persistent panel.

### QA checklist (6 points)

1. Zoompan removed in B1/3/4/5 — PASS. Paired grabs 5 s apart in beats 1
   and 4 show the diagram itself changing (marker position, bar values,
   mixture position) at identical framing; no scale change anywhere.
2. B2 color-blindness visual — PASS (defective cone crossed out +
   simulated palettes, labelled, both orientations).
3. B4 CIELUV/CIELAB labels — PASS ("fix: CIELUV / CIELAB stretch XYZ
   until distances match perception").
4. B6 three-part recap — PASS (all three cards verified in grabs, both
   orientations).
5. "1931" / "2,161 colors" key-fact labels — PASS ("EST. 1931" in B3;
   counter reaching 2,161 in B5; also in the beat headers' panels).
6. Portrait titles format — PASS (title card + brief per-beat headers,
   full-frame visuals, no persistent panel).

### Fixes made during the completion pass

- anim.py B3: added the live (x, y) readout next to the wavelength
  (the brief requires both; only wavelength was implemented).
- anim.py B4: A/B proportion labels were swapped relative to the
  mixture marker position; fixed (A = 1 − u).
- make_clips.py overlay_b2: in portrait the LMS-balance panel and the
  CVD panel overlapped in the second half; portrait now swaps to the
  CVD panel alone at t≥5 s (landscape keeps both, they do not overlap).
- anim.py portrait layouts: B1 footer, B3 footer and B5 counter/sub-line
  sat in the burned-in caption zone and collided with captions; raised
  clear of it (B5 portrait swatches slightly smaller to make room).
- make_clips.py render_gen: generated-beat frames are now saved as
  quality-92 JPEG instead of PNG (PNG saves of photographic frames cost
  ~12 s/frame on this VM and got two builds killed mid-encode; the
  generated footage is visually unaffected).

### Re-verification (Nov 26, this build)

- out/seg_durs.json unchanged: [27.470, 29.087, 33.861, 30.183, 30.522,
  29.922]; plain landscape = plain portrait = 181.154 s (target
  181.15 ± 0.1). Subtitles (34 cues × 7 languages, last cue 181.043 s)
  untouched and still in sync.
- All 6 outputs: video duration == audio duration within 0.03 s;
  audio channels == 2 everywhere.
- Volumedetect, with-intro-outro landscape, 20 s windows: sting window
  −19.9 dB, narration windows −30.5…−32.6 dB, final window (outro)
  −20.3 dB — no silent windows.
- Frame grabs viewed for every beat in landscape and for beats
  1/2/3/4/5/6 in portrait (verify/), including the animation pairs and
  the post-fix portrait beats 1/2/5.

### Known imperfections

- Cone curves remain Gaussian approximations (peaks ~445/535/565 nm),
  not tabulated Stockman–Sharpe data (as before).
- The chromaticity fill is a smoothed schematic (max-channel
  normalised); faint radial shading from the white region remains —
  the locus outline and readouts are the accurate part.
- B2/B6 visuals still loop the 10 s generated clips ~3× per beat;
  overlays are phase-locked to the loop, so the CVD panel and recap
  cards re-appear each loop.
- B4's perceived-difference bars are illustrative (deliberately uneven
  lengths), not measured MacAdam-ellipse data.
- Build environment note: the VM was running ~13 episode builds at
  once; several build processes were killed by tool/runtime limits.
  The build was therefore run in verified stages (see finish_build.py,
  resume_portrait_b2.py, resume_portrait_135.py, *-log.txt). Do not run
  two builds concurrently in this folder.

### Mac sync

Sync status: see the final line of this section (updated after the
sync attempt). Frame caches (frames_anim/, frames_anim_portrait/,
~370 MB of regenerable intermediates) and title_frames_* are not part
of the sync, same as out/seg and out/pseg; everything needed to
rebuild — code, assets, clips, subtitles and all 6 outputs — is.
SYNC-STATUS: DONE Nov 26 — Mac was online; 132 files (code, scripts,
audio, subtitles, panels, headers, stills, gen, all 12 clips, all 6
outputs, verify grabs, logs, this manifest) written to
<local-mirror>/episodes/ep4-lms-pantone-xyz/
via files.write, each confirmed with matching byte counts. Only the
regenerable frame caches (frames_anim/, frames_anim_portrait/) and
title_frames_* were not copied, per the intermediate-skip rule above.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 23 on-screen strings (panels.py + anim.py + make_clips.py); clips re-rendered (landscape + portrait). Sources fixed only; plain cuts/joins rebuild via the local build_all.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=916 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 476-567, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 52.5° (accent lands at ~84.2° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (52.5°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 28, 2026 (manuscript-review fixes, owner-approved): (1) Pantone count updated: 2,161 (2019) → 2,390 (Pantone added 229 colors in Feb 2023). On screen: panels.py panel 5 now reads "2,390 colors — one ink formula each"; anim.py's counter now climbs to 2,390 and the "(2019)" labels are dropped in both orientations. The count was SPOKEN too — ASR of the old beat-5 take confirmed it said "As of 2019, it held 2,161 colors" (the earlier "text-only" note in this manifest's history was wrong) — so Beat 5 was RE-RECORDED with Rueful Umbrella (avocado_v2:vd2_somber_umbrella): narration now "It currently holds two thousand, three hundred ninety colors." New take 29.04 s vs old 30.79 s (−6%); ASR QC pass (clean head, corrected sentence spoken verbatim). Old take kept as audio-umbrella/beat5.mp3.bak. Changed: script.md, panels.py (NARR beat 5 + panel 5), anim.py, script.{fr,es,it,pt,zh,pa}.md (beat-5 sentence re-translated), source.md (updated to mirror the Doc-side fix). (2) Owner ruling — shoehorn, not horseshoe: the word in script.md's closing clip note, diagrams.py's docstring and make_clips.py's comment now reads "shoehorn". Those were a structural note and code comments only — the Ep4 mention was never spoken narration, so no re-record for this item. Subtitles regenerated via make_subtitles.py: EN SRT carries "It currently holds two thousand, three hundred ninety colors." Needs a clean rebuild (panels + narration changed).

- Nov 28, 2026 (beat-1 rework — owner: "instead of looping so many times, loop it a few times and then show lighting going through an eye and firing the cone cells"; scene order left open, decided from the narration): IDENTIFICATION — beat 1's visual was clips/beat1.mp4, a 10.0 s programmatic sweep (anim.draw_b1: 3 s curve trace, then the wavelength marker sweeping at a 6 s period, ~1.1 passes per play). Across the 29.95 s beat the build looped it ~3x (4 plays, the 4th cut off inside its trace), so viewers saw ~3.4 sweeps and the trace-in 4 times. ORDER — eye scene FIRST, sweep second: the narration opens on the eye ("Start with the eye itself... your retina detects it. Inside your eye sit three types of cone cells") and only turns to wavelengths at "One peaks at long wavelengths..." — ASR (faster-whisper small.en, word timestamps): that line starts at raw 13.88 s = segment 15.09 s (atempo 0.92). SWITCH — B1_SWITCH = 15.09 s in make_clips.py; the 0.8 s crossfade (14.69–15.49 s) straddles the pause after "...different part of the spectrum." NEW CLIP — anim.draw_b1_eye (cross-section eye: cornea, iris/pupil, lens, retina arc, optic nerve; light rays bend through the lens to a focal point where 9 cone cells in an L/M/S pattern flare — each cone's brightness is its resp_at() response to the beam's wavelength (610/530/450 nm, then white) times a focal falloff, so the firing pattern previews the sweep) joined by anim.draw_b1_v2 to the sweep via a PIL blend; the sweep keeps draw_b1's readouts/highlighting exactly, with a shorter 1.6 s trace and a 4.4 s period. draw_b1 itself was parametrised (trace_dur/sweep_start/sweep_period, defaults = the old behaviour). Rendered by make_clips.render_beat1 (shared with make_portrait_clips.py) at FULL segment length: 30.27 s, TRUE 30 fps, 908 frames (visual standards 6+10), so build_umbrella's loop_fc takes its passthrough path. VERIFIED — marker tracking on the rendered landscape clip (79 samples): full 380–700 nm range with 3 peaks >660 nm = 3 full sweeps inside the beat; the episode's real build_umbrella.py run on the VM: seg1 = 29.948 s (unchanged), the frame at 10.0 s shows the eye scene continuing (no loop restart), portrait pseg1 frames show the persistent LMS banner and the MarginV-330 captions clear of the scene. Old clips kept as clips/beat1-sweep.bak.mp4 + clips/portrait/beat1-sweep.bak.mp4. Grabs in verify-b1eye/. Narration untouched — nothing re-recorded. NOTE: the same VM test build shows the plain at 195.88 s vs the VM's stale 197.85 s outputs — the old seg_durs entry for beat 5 predated the Nov 28 Pantone re-record (29.04 s take); every segment matches its current audio exactly, so that delta is VM staleness, not a change from this rework. NEEDS the owner's clean rebuild (clean_all + build_all, ep4 only).

- Nov 28, 2026 (beat-3 rework — owner: "the chromaticity diagram is another animation that you don't want to loop too often. maybe show a bunch of scientist studying people's eye and then mapping this diagram. something that looks nice"): IDENTIFICATION — beat 3's visual was clips/beat3.mp4, a 10.0 s programmatic diagram (anim.draw_b3: locus trace over 4.5 s, white point at 5.2 s, closing text at 7.6 s) looped ~3.8x across the 37.83 s beat, so the locus traced ~3 full times. NEW CLIP — make_beat3.render_beat3 (new module make_beat3.py; make_clips.py + make_portrait_clips.py now call it for beat 3) renders the FULL segment length: 38.13 s, true 30 fps, so loop_fc takes its passthrough path. Layout: (1) generated 1930s laboratory scene (gen/media-generation-ep4-beat3-lab-0-e474290b-b261-498c-ba47-e8a2d610a53f.mp4 — a scientist adjusts the dials of a period colour-matching apparatus while a colleague records measurements; warm cinematic light, no legible text) 0–10 s, over "In 1931, the CIE … they defined a standard observer"; (2) 0.8 s crossfade into a generated close-up of hands plotting measurement points onto a large chart (gen/media-generation-ep4-beat3-plotting-0-fdf61d8f-db85-4652-906e-12e17ec4e3c5.mp4) ~10–18.4 s, over "…an idealized average of human color vision, built from matching experiments"; (3) 0.8 s crossfade centred on 17.97 s (production EN SRT onset of "The result is the XYZ color space") into anim.draw_b3 UNCHANGED, its 10 s design timeline stretched over 15 s — the locus traces exactly ONCE, then the completed diagram holds settled to the end; the white-point / "Y = brightness" readout lands ~25.4 s, on the narration "Y carries the brightness; X and Z carry the color" (25.53 s). Portrait: footage gets render_gen's blurred-pad treatment (centred band, clear of the banner and caption zones); the diagram is draw_b3's native portrait layout. anim.py NOT touched by this rework (verified by md5 — draw_b3 used as-is; the beat-1 worker's anim.py functions untouched). Old clips kept as clips/beat3-loop.bak.mp4 + clips/portrait/beat3-loop.bak.mp4. Grabs in verify-b3xyz/. Narration untouched — nothing re-recorded; segment duration unchanged (37.83 s). Rides the same owner clean rebuild as the beat-1 rework (clean_all + build_all, ep4 only).

- Nov 28, 2026 (beat-5 Pantone page — stale-clip fix + card redesign; owner, watching the built episode: the Pantone chapter "is great but this image could be much better and actually look like pantone cards"): ROOT CAUSE, plainly — the Nov 28 manuscript fix DID land at the source (panels.py panel 5 -> "2,390 colors — one ink formula each"; anim.py counter target 2161 -> 2390, "(2019)" dropped; beat-5 narration re-recorded: "It currently holds two thousand, three hundred ninety colors"), but clips/beat5.mp4 was a baked 10.0 s clip last rendered Nov 27 01:21 EST, BEFORE the fix, and clean_all/build_all never re-render clips — so every build since showed "2,161 / Colors in the library (2019)" on screen while the narration said 2,390. The owner caught the mismatch from the built video (frame proof: old clips/beat5.mp4 @9.5 s). REDESIGN — anim.draw_b5 rewritten (new B5_PANTONE table + _b5_card tile renderer; reveal schedule 0.28 s/card, counter ease to 2,390 over 8.5 s, caption text and 10.0 s duration all unchanged): each card is now a Pantone-style chip — large colour field (~75% of the card) over a clean white label band carrying "PANTONE" in bold caps with a real-format code beneath (codes picked so the real colour's hue family matches the card: 185 C, 151 C, 1235 C, 376 C, 339 C, 2925 C, 2728 C, 527 C, 239 C, 4635 C, Cool Gray 10 C, Warm Gray 1 C, 202 C, 171 C, 382 C, Process Cyan C, 315 C, 511 C, plus portrait-only 1215 C, 203 C, 310 C, Cool Gray 11 C, 7555 C, 360 C), soft drop shadow, rounded paper corners, on the series' dark background. 24 DISTINCT colours (landscape shows 18 in its 6x3 grid, portrait all 24 in its 4x6 grid) — the old grid drew 12 colours with rows 1 and 3 identical. RE-RENDERED from the current sources via make_clips.render_diagram: clips/beat5.mp4 + clips/portrait/beat5.mp4 (10.000 s, 30 fps, same as before). VERIFIED from the rendered clips: settled landscape @9.5 s shows the new chips + "2,390 / Colors in the library / one ink formula each" (no "(2019)"); mid-reveal @4.0 s shows 15 cards with the counter climbing (1,089); settled portrait @9.5 s shows 24 distinct chips + "2,390 colors". Old clips kept as clips/beat5-2161.bak.mp4 + clips/portrait/beat5-2161.bak.mp4; pre-edit source kept as anim.py.bak-b5pantone. Grabs in verify-b5pantone/ (before-land-9.5 / after-land-9.5 / after-land-4.0 / after-port-9.5). SWEEP (same staleness check on the neighbouring baked clips): settled frames of clips/beat2.mp4 and clips/beat6.mp4 extracted and read — beat 2 shows the colour-blindness / LMS-balance overlays, beat 6 the EYE—LMS / MATH—XYZ / INK—PANTONE recap cards; both match the current overlay sources in make_clips.py and neither carries any count or date — CLEAN, not re-rendered. A repo-wide grep confirms no "2161"/"2,161"/"(2019)" string remains in any .py source. CONCURRENCY: anim.py was edited surgically (beat-5 code only) while the beat-4 ruler worker was editing the same file — file re-read fresh before the edit, py_compile passes, draw_b4_flaw/draw_b4_v2 verified present after, and a post-edit re-render of draw_b5 is pixel-identical to the verified test frame. Rides the next owner ep4 rebuild alongside the beat-4 ruler page (no separate rebuild).

- Nov 28, 2026 (beat-4 flaw page rebuild — owner: the old page "is trying to show non uniformity of the color space but i just dont get it"; he picked the LABELLED RULER design over a two-pair contrast): IDENTIFICATION — the page is beat 4's second half (anim.draw_b4, clip t ≥ 5.2 in the old 10 s loop unit): six swatches on an xy line ((0.30, 0.34) → (0.475, 0.615)) with five orange bars of INVENTED lengths (hard-coded [0.25, 0.9, 0.4, 1.0, 0.55], non-monotonic) — the "Known imperfections" note above ("B4's perceived-difference bars are illustrative... not measured MacAdam-ellipse data") is now SUPERSEDED. GHOST IDENTIFIED — the faint chromaticity shoehorn bleeding through the swatches in the owner's screenshot is build_umbrella.loop_fc's 0.8 s crossfade at each loop join of the 10 s clip (verified: the previously built seg4 frame at 9.75 s shows the shoehorn + A/B markers ghosting through the flaw page; the raw clip frame is clean). The full-length render never loops, so the ghost cannot recur (new built seg4 at 9.75 s shows the pure mixing page). NEW PAGE — anim.draw_b4_flaw: a labelled ruler on a clean dark background. Top row ("Equal steps in XYZ numbers"): a straight line through XYZ space from (0.110, 0.050, 0.380) to (0.320, 0.510, 0.240), sampled at EQUAL XYZ steps — every step X +0.042, Y +0.092, Z −0.028, printed on the page — six swatches sitting ON equally spaced ticks labelled 0–5 with their (x, y) coordinates. The path runs blue → green, where MacAdam ellipses shrink ~3×, and every point is inside the sRGB gamut before a uniform ×1.5231 display scale (brightest linear channel → 1.0). Bottom row ("How big those steps look to the eye"): the same colours re-plotted by REAL CIELAB ΔE — chip positions from cumulative ΔE, thin connectors from each top swatch down to its chip, every gap labelled with its ΔE. THE NUMBERS (XYZ after the display scale; xy; CIELAB D65; ΔE76 between neighbours; display sRGB via the episode's 1/2.2 gamma):
  | i | XYZ | xy | Lab | sRGB |
  | 0 | (0.168, 0.076, 0.579) | (0.204, 0.093) | (33.17, 68.41, −77.24) | (103, 22, 203) |
  | 1 | (0.232, 0.216, 0.536) | (0.235, 0.220) | (53.63, 12.13, −37.88) | (108, 124, 192) |
  | 2 | (0.295, 0.356, 0.493) | (0.258, 0.311) | (66.24, −15.79, −11.83) | (112, 169, 180) |
  | 3 | (0.359, 0.497, 0.451) | (0.275, 0.380) | (75.86, −34.35, 9.30) | (116, 202, 167) |
  | 4 | (0.423, 0.637, 0.408) | (0.288, 0.434) | (83.79, −48.27, 27.84) | (120, 231, 153) |
  | 5 | (0.487, 0.777, 0.366) | (0.299, 0.477) | (90.63, −59.42, 44.85) | (124, 255, 137) |
  ΔE per step: 71.66 / 40.21 / 29.72 / 24.50 / 21.45 (monotonic, ratio 3.34×); cumulative fractions of the perceived row: 0 / 0.382 / 0.597 / 0.755 / 0.886 / 1. REVEALS (ASR faster-whisper small.en word timestamps, raw / atempo 0.92) — beat 4 is now rendered FULL-LENGTH by make_clips.render_beat4 (34.17 s, true 30 fps, loop_fc passthrough; draw_b4 parametrised with flaw_at so draw_b4_v2 can hold the mixing page): 0.8 s crossfade centred on B4_SWITCH = 11.87 ("But", raw 10.92); ruler draws in after the turn; perceived chips slide from their ticks to their ΔE positions at B4_EYE = 18.24 ("do" of "do not look like equal steps", raw 16.78); the fix line appears at B4_FIXLABEL = 21.57 ("So later models, CIELUV and CIELAB...", raw 19.84); the perceived row straightens into equal spacing over 2.6 s from B4_FIX = 30.13 ("stretching the space until distances matched perception", raw 27.72), its label swapping (sequential fade) to "CIELAB / CIELUV — stretched until the steps match" (portrait: "CIELAB / CIELUV — steps now match", width). TECHNIQUE NOTES — PIL text ignores the fill's alpha byte on an RGB base (shapes blend, text does not; measured Nov 28, 2026), so fading texts in draw_b4_flaw composite through a transparent layer; and a direct crossfade of the two row labels read as mush in stills, hence the sequential fade. VERIFIED — frames at every state in verify-b4ruler/ (mixing, crossfade midpoint, ruler only, warped + ΔE, fix line, mid-straighten, straightened end; portrait warped + end); chip positions measured programmatically (chip 1 centre x: 538 warped → 439 mid-straighten → 356 straight; prediction 439.7); the episode's real build_umbrella.py run on the VM: seg4 = pseg4 = 33.867 s (unchanged), plains 195.88 s in both orientations; portrait page clears the persistent banner and the MarginV-330 caption zone. Old clips kept as clips/beat4-loop.bak.mp4 + clips/portrait/beat4-loop.bak.mp4; pre-edit sources as anim.py.bak-b4ruler / make_clips.py.bak-b4ruler / make_portrait_clips.py.bak-b4ruler; draw_b4's legacy 10 s path now draws the same ruler with loop-local reveal times. anim.py's beat-1 functions and make_beat3.py untouched (diffed against the fresh .bak: only beat-4 code changed). Narration untouched — nothing re-recorded. Rides the owner's NEXT ep4 clean rebuild (the build already running when this landed does not include it).
- Nov 28, 2026 (beat-5 Pantone FAN GUIDE — owner, on the chip-grid version delivered the same day: "this pantone animation sequence is just not cool enough. we want to see the classic pantone booklet"): the grid is replaced by the iconic object itself — a Pantone fan guide, drawn programmatically in anim.py (no generated video: AI text garbles, and every code must stay crisp). NEW CODE — B5_PAGES distributes the unchanged B5_PANTONE colour/code table by hue family across 10 pages (reds 185/202/171; oranges & browns 151/7555/4635; yellows 1235/1215; yellow-greens 382/376; greens 339/360; cyans/teals Process Cyan/310/315; blues 2925/2728; violets 527/511; magentas/pinks 239/203; greys Cool Gray 10/Cool Gray 11/Warm Gray 1 — all 24 colours); _b5_colour_layer draws each page as a long paper strip carrying its chips in the outer stretch, hugging the page's lower edge — in the open fan each page is covered by the steeper pages above it, so the outer lower rim is the band that stays visible, exactly where a real fan guide shows its colours; each chip is a colour field over a white label band with its code. _b5_cover_layer draws the cover page (clean white page: "PANTONE" / "FORMULA GUIDE" / rule / "Solid Coated", a mini colour bar near the bound end, and the page block showing under it as the deck's thickness). SEQUENCE (10.0 s clip, counter behaviour UNCHANGED — same ease to 2,390 over 8.5 s, same captions): 0–1.05 s the closed deck fades in and settles a few px into place on its ground shadow, cover on top, metal rivet (concentric shaded discs + highlight) at the pivot; from 1.05 s the colour pages peel off the stack one after another (page i starts at 1.05 + (i−1)·0.58 s, rotates over 1.5 s eased), each sliding out under its already-placed neighbour, cascading red → orange → yellow → green → cyan → blue → violet → magenta → greys; the last page settles at ~7.8 s and the full rainbow fan holds while the counter completes at 8.5 s. Geometry: landscape pivot (296, 674), pages 600 long × 92 wide, fan −74° → −1° in 7.3° steps; portrait re-staged — pivot (150, 1000), pages 580 × 84 fanning upward −95° → −21°, counter moved below the deck (36, 1130) — clear of the top banner and the MarginV-330 caption zone in both orientations. Page layers are cached per (W, H); settled/closed rotations are cached per page (the fan's static states dominate the clip's second half). _b5_card is retired with the grid. RE-RENDERED via make_clips.render_diagram: clips/beat5.mp4 + clips/portrait/beat5.mp4 (10.000 s, 30 fps, unchanged). VERIFIED from the encoded clips (grabs in verify-b5fan/): closed deck @0.6 s (cover legible, page block + rivet), mid-fan @4.0 s (four pages peeled, counter at 1,089), settled @9.5 s (full fan, ALL 24 codes legible in both orientations, counter "2,390" with the "Colors in the library / one ink formula each" caption; portrait "2,390 colors"). An earlier iteration centred the chips along the whole strip — in the fan the inner chips were buried under neighbouring pages and only label fragments showed; the outer-rim placement fixed it (both iterations' frames were read before proceeding). Old grid clips kept as clips/beat5-grid.bak.mp4 + clips/portrait/beat5-grid.bak.mp4 (the pre-grid beat5-2161.bak.mp4 pair stays as it was); pre-edit source kept as anim.py.bak-b5fan. CONCURRENCY: anim.py re-read fresh immediately before the splice (md5 unchanged since first read — the beat-2 fps worker's changes live in make_clips.py); only draw_b5 and its new helpers were replaced/added, py_compile passes, and draw_b1_eye/draw_b1_v2/draw_b4_flaw/draw_b4_v2 verified present after the edit. Narration untouched — nothing re-recorded; segment/episode durations unchanged. Rides the owner's next ep4 clean rebuild together with the beat-2 frame-rate fix.

- Nov 28, 2026 (beat-2 frame-rate fix — owner, watching the new build: "the lms color temperature animation needs to be upgraded to higher frame rate"): IDENTIFICATION — the animation is beat 2's LMS colour-temperature overlay: make_clips.overlay_b2 drawn over the generated adaptation clip (gen/media-generation-ep4-beat2-adaptation-*.mp4) — a warm/cool sinusoid (u = 0.5 + 0.5*sin(0.9t)) driving the LMS balance bars (L = 0.55 + 0.4u, M = 0.62, S = 0.95 - 0.4u; "Warm light"/"Cool light"; "Paper stays white"), with the CVD panel in the beat's second half. DIAGNOSIS (measured, not assumed) — container: 30 fps, 300 frames, 10.000 s in both orientations, but EFFECTIVE unique-frame rate was 15 fps: consecutive-frame analysis of the old clip (320x180 luma) found only 149 real transitions among 299 — duplicate transitions averaged |delta| 0.052 (compression noise) vs 2.435 for real ones — and the old built seg2's frames 44/45 were PIXEL-IDENTICAL (diff 0.0). The parameter itself is continuous (no steps, no Kelvin stops in the math); it was sampled at the house render rate (t = k/15, make_clips FPS=15) and each sample frame-doubled by the -r 30 encode; the base footage was likewise extracted at fps=15 from its 24 fps source, using only 150 of its 240 frames. Bar-width proof (L bar, frames 30-49, landscape): [272, 272, 275, 275, 277, 277, ...] — every width held exactly 2 frames. BUILD-CHAIN CEILING — build_umbrella.loop_fc conforms every clip with fps=30 and segments encode -r 30, so a 60 fps source would be dropped to 30 in the built episode; the deliverable is therefore a TRUE unique-frame 30 fps clip, and that is what was made. FIX AT THE SOURCE (make_clips.py only; pre-edit copy make_clips.py.bak-b2fps) — new GEN_FPS = {2: 30}: gen_frames(idx, fps) extracts the source at the beat's rate into its own cache dir (frames_anim/gen2_30fps, 300 frames; the 15 fps cache is untouched), render_gen gained an fps parameter (overlay state computed at t = k/fps, so the temperature and bars change on EVERY frame with continuous interpolation), and encode() takes the input framerate. Beat 6 keeps the 15 fps path byte-for-byte in behaviour; make_portrait_clips.py needed no edit — it inherits beat 2's 30 fps via GEN_FPS. RE-RENDERED clips/beat2.mp4 + clips/portrait/beat2.mp4 (30 fps, 300 frames, 10.000 s, dimensions unchanged); old clips kept as clips/beat2-15fps.bak.mp4 + clips/portrait/beat2-15fps.bak.mp4. AFTER NUMBERS — new clip L-bar widths, frames 30-49: [272, 274, 275, 276, 277, 278, 278, 279, 280, 281, 281, 282, 283, 283, 284, 284, 284, 285, 285, 285] — intermediate states that did not exist before (274, 276, 279, 282...); the few repeated widths sit where the sinusoid nears its peak and the true per-frame motion is sub-pixel. Portrait likewise: [390, 392, 393, 394, 396, 398, 399, 400, ...] vs the old [390, 390, 393, 393, ...]. The base footage now keeps all 24 unique source frames per second. VERIFIED THROUGH THE REAL BUILD (build_umbrella.py run on the VM): seg2 = pseg2 = 32.566667 s — IDENTICAL to the pre-change segments; seg2's panel region over 0-9 s has NO pixel-identical consecutive pair (min |delta| 0.0393, vs exact 0.0 duplicates before), and the seg2/pseg2 bar-width series match the new clips frame for frame, so the smoothness survives the fps=30 conform and the loop crossfades. Grabs in verify-b2fps/ (old-seg2-1.467/1.500 — the identical pair; new-clip-frame31/32/33 + new-seg2-frame31/32/33 — consecutive distinct frames). Content, timing, duration and narration untouched — only temporal smoothness changed. Rides the owner's next ep4 clean rebuild together with the beat-5 fan-guide rework.

- Nov 28, 2026 (beat-5 fan TAIL fix — owner, on the landing spot-check of the fan-guide build: the settled 2,390 fan held only ~0.3 s before the clip looped and the deck re-opened under the closing narration; his call: "Fix the fan tail first, then publish Ep4"): DIAGNOSIS (measured) — clips/beat5.mp4 + clips/portrait/beat5.mp4 were 10.000 s against a 31.565 s segment (audio-umbrella/beat5.mp3 29.040 s / atempo 0.92; this episode's build has NO TAIL_PAD — seg_durs are pure audio/atempo). build_umbrella.loop_fc therefore chained n=4 plays with 0.8 s xfades (joins at ~9.2 / ~18.4 / ~27.6 s into the segment); the last join crossfaded back to the closed deck at ≈172.2 s in the WIO final and the counter re-ran 50 → ~950 over the beat's final ~3 s ("It is the ink itself."). FIX AT THE SOURCE — new make_clips.render_beat5 (mirrors render_beat4): renders the FULL segment length at true 30 fps (31.87 s = segment 31.565 + 0.3 s headroom, so loop_fc takes its passthrough path); the draw_b5 sequence itself is UNTOUCHED (closed deck → 10 pages peel → counter completes at 2,390 at 8.5 s, all 24 codes). draw_b5 is clamped for t ≥ 8.5 s (ease() saturates; counter pins at 2,390) — verified pixel-identical at t = 9.5 / 25.0 / 31.8 s in both orientations — so frames from B5_SETTLE = 9.5 s on reuse the one settled frame and the SETTLED FAN HOLDS to the end of the beat. make_clips.py __main__ and make_portrait_clips.py now call render_beat5 for beat 5 (render_diagram retired for this beat); pre-edit sources kept as make_clips.py.bak-b5fantail / make_portrait_clips.py.bak-b5fantail. RE-RENDERED clips/beat5.mp4 + clips/portrait/beat5.mp4: 31.867 s, 956 frames, true 30 fps (was 10.000 s / 300). Old 10 s clips kept as clips/beat5-loop.bak.mp4 + clips/portrait/beat5-loop.bak.mp4. VERIFIED — clip frames: mid-peel @4.0 s counter at 1,089 (identical to the fan-guide pass's verified mid-fan value), settled @9.5 s (full fan, 24 codes legible, "2,390"), tail @30.9 s still the settled fan in BOTH orientations (no re-opened deck, no mid-count). Single-beat test through build_umbrella's OWN loop_fc/loudnorm_fc code and its exact seg5/pseg5 ffmpeg commands: loop_fc returns the passthrough "[0:v]fps=30[lv]" for both orientations (no xfade — no loop join exists in the segment), seg5 = 31.567 s / pseg5 = 31.566 s — segment durations UNCHANGED, so the already-prepared Ep4 publishing chapters and Studio SRT stay valid; the built test segments show the settled fan at 28.5 s (the old re-open point) and at 31.3 s, portrait carrying the persistent "Pantone" banner and the closing caption over the held fan. Grabs in verify-b5fantail/. Narration untouched — nothing re-recorded. NEEDS the owner's clean rebuild before Ep4 publishes (clean_all + build_all, ep4 only — segments are cached, clean is mandatory).

- Nov 30, 2026 (French dub recorded — Savvy Trinket): full Ep4 French dub recorded with Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k), the owner's French voice pick (Nov 27, 2026; see ep1-intro/dub-fr/casting-fr.md), replicating the Ep1 dub-fr pipeline end to end. Spoken script in dub-fr/spoken-script.fr.md (adapted from script.fr.md: acronyms as spaced letter names — "L M S", "X Y Z", "C I E", "C I E L U V", "C I E L A B"; em dashes to colons/commas; the year 1931 written out in words; the Pantone count already in words in the source), per-beat texts in dub-fr/texts/, raw takes in dub-fr/raw/, atempo fits in dub-fr/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-fr/fitted/. One rescue: beat 6's speed-100 take ran long (31.968 s, fit 1.155 — just past the comfort band) and the TTS proved deterministic at identical settings, so the take was re-synthesized at TTS speed 105 (26.400 s, fit 0.954; slow take kept as raw/beat6-slow.bak.mp3) and ASR-verified separately (note appended to dub-fr/asr-raw.log). QC: faster-whisper (small, fr) sentence-exact on all 6 beats (the 2 390 Pantone count verified value-exact), no silences >1.2 s, exact voice ID on every take. Tempo fits (FR raw / EN raw): beat1 1.030, beat2 1.102, beat3 1.034, beat4 1.038, beat5 1.037, beat6 0.954 — all inside the ~0.95–1.15 comfort band; fitted durations match the English audio-umbrella files within 13 ms. Studio track: dub-fr/ep4-lms-pantone-xyz-french-audio-track.m4a (AAC 128k, 48 kHz stereo, language fra), assembled to the published English final's structure — the final's own sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.1 s tail — 212.900 s, exactly the published final's duration; integrated −15.90 LUFS incl. sting, spot ASR confirms beat 3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Spanish dub recorded — Determined Lighthouse): full Ep4 Spanish dub recorded with Determined Lighthouse (avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k), the owner's Spanish voice pick (Nov 29, 2026; see ep1-intro/dub-es/casting-es.md), replicating the Ep1 dub-es pipeline end to end. Spoken script in dub-es/spoken-script.es.md (adapted from script.es.md: acronyms as spaced letter names — "L M S", "C I E", "X Y Z", "C I E L U V", "C I E L A B"; the year written as words, "mil novecientos treinta y uno"; the coordinate letters in beat 3 given articles — "La Y lleva el brillo; la X y la Z llevan el color" — so they read as names; neutral tú register as in the source), per-beat texts in dub-es/texts/, raw takes in dub-es/raw/, atempo fits in dub-es/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-es/fitted/. One fit-driven rescue: beat 1 ran 32.112 s at natural pace on two successive takes (fit 1.166, over the 1.15 band edge; both kept as raw/beat1-take1.mp3 / raw/beat1-take2.mp3) and was re-recorded at TTS speed 107 (28.152 s, fit 1.022, ASR-clean). QC: faster-whisper (small, es) sentence-exact on all 6 beats (beat 5's 2,390 colours verified), no silences >0.9 s, exact voice ID on every take, no false starts or repeats. Tempo fits (ES raw / EN raw): beat1 1.022, beat2 1.099, beat3 1.050, beat4 1.069, beat5 0.998, beat6 0.984 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 14 ms. Studio track: dub-es/ep4-lms-pantone-xyz-spanish-audio-track.m4a (AAC 128k, 48 kHz stereo, language spa), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent ~7 s tail — 212.900 s, exactly the published final's duration; integrated −15.96 LUFS incl. sting, narration windows −18.4…−18.8 dB mean volume, spot ASR confirms beat 3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Italian dub recorded — Affectionate Suitcase): full Ep4 Italian dub recorded with Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), the owner's delegated Italian voice pick (Nov 30, 2026; audition #1 — see ep1-intro/dub-it/casting-it.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-it/spoken-script.it.md (adapted from script.it.md: acronyms as spaced letter names; em dashes to colons/commas; "L M S", "X Y Z", "C I E", "C I E L U V", "C I E L A B" spaced; the year 1931 written out (millenovecentotrentuno); the Pantone count already in words in the source), per-beat texts in dub-it/texts/, raw takes in dub-it/raw/, atempo fits in dub-it/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-it/fitted/. Studio track assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent tail. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
 QC: faster-whisper (small, it) sentence-exact on all 6 beats (beat 5's Pantone count 2,390 verified), no silences >0.8 s, exact voice ID on every take. Tempo fits (IT raw / EN raw): beat1 1.004, beat2 1.067, beat3 1.067, beat4 1.035, beat5 1.079, beat6 1.093 — all inside the 0.85–1.15 comfort band, no retakes needed. Studio track: dub-it/ep4-lms-pantone-xyz-italian-audio-track.m4a (AAC 128k, 48 kHz stereo, language ita) — 212.900 s, exactly the published final's duration; integrated −15.93 LUFS incl. sting, spot ASR confirms beat 3 in its window.

- Nov 30, 2026 (Portuguese dub recorded — Adoring Flower): full Ep4 Portuguese dub recorded with Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k), the delegated Portuguese voice pick (Nov 30, 2026; audition #6 — the only candidate whose audition fit, 0.947, sat inside the comfort band, while the entire male bench fit 1.164–1.323; see ep1-intro/dub-pt/casting-pt.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-pt/spoken-script.pt.md (adapted from script.pt.md: acronyms as spaced letter names — "L M S", "X Y Z", "C I E", "C I E L U V", "C I E L A B"; the year 1931 written out as "mil novecentos e trinta e um"; em dashes to colons/commas; the Pantone count already in words in the source), per-beat texts in dub-pt/texts/, raw takes in dub-pt/raw/, atempo fits in dub-pt/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-pt/fitted/. QC: faster-whisper (small, pt) sentence-exact on all 6 beats (beat 5's Pantone count 2.390 verified value-exact), no silences >0.67 s, exact voice ID on every take. Tempo fits (PT raw / EN raw): beat1 0.995, beat2 1.114, beat3 0.957, beat4 1.031, beat5 0.957, beat6 1.017 — all inside the 0.85–1.15 comfort band, no speed rescues needed. Studio track: dub-pt/ep4-lms-pantone-xyz-portuguese-audio-track.m4a (AAC 128k, 48 kHz stereo, language por), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.1 s tail — 212.900 s, exactly the published final's duration; 3,322,960 B; integrated −15.90 LUFS incl. sting. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Chinese dub recorded — Deliberate Pillar): full Ep4 Chinese (Simplified, Mandarin) dub recorded with Deliberate Pillar (avocado_v2:vd2_exacting_pillar), the delegated Chinese voice pick (Nov 30, 2026; see ep1-intro/dub-zh/casting-zh.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-zh/spoken-script.zh.md (adapted from script.zh.md: Simplified Chinese used as written — Latin tokens stay as Latin tokens, "LMS", "CIE", "XYZ", "CIELUV", "CIELAB", "Pantone"; NO spaced-letter respelling, unlike FR/ES; the year 1931 and the Pantone count in words as in the source), per-beat texts in dub-zh/texts/, raw takes in dub-zh/raw/, atempo fits in dub-zh/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-zh/fitted/. Rescues: beat 2 re-recorded at TTS speed 119 (fit 0.931); beat 3's group 2 stopped after "其结果就是 XYZ 色彩空间。", leaving a 9.50 s silence and dropping the next sentence entirely — the two sentences were re-recorded separately (both ASR-verified) and spliced in (pieces in raw/beat3-groups/). QC: faster-whisper (small, zh) sentence-exact on all 6 beats after repair (verification note appended to dub-zh/asr-raw.log; beat 5's 2390 Pantone count verified value-exact), no silences >1.0 s in the final raws, exact voice ID on every take. Tempo fits (ZH raw / EN raw): beat1 1.147, beat2 0.931, beat3 0.972, beat4 0.994, beat5 1.077, beat6 1.149 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 14 ms. Studio track: dub-zh/ep4-lms-pantone-xyz-chinese-audio-track.m4a (AAC 128k, 48 kHz stereo, language zho), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.4 s tail — 212.900 s, exactly the published final's duration; 3,317,552 B; integrated −15.95 LUFS incl. sting, spot ASR confirms the repaired beat 3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
