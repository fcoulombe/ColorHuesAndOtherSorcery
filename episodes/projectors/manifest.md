# Episode 23 — Projectors Technology — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here to rebuild every output into `out/`
(it re-renders headers, all segments, titles and sting joins).
`make_clips.py` regenerates the programmatic clips; `make_subtitles.py`
regenerates the translated scripts + SRTs.

## Inputs
- `script.md` — narration per beat (source of truth for words). 480 words,
  6 beats, paraphrased from `source.md` (the Doc's "Displays" tab).
  Spaced spellings for TTS ("D L P", "three L C D", "L Co S", "U H P");
  `panels.py` carries the DISPLAY version for captions.
- `clips/beat1.mp4` — generated atmospheric clip (media.generate_video,
  Nov 25, 2026): "A video projector in a dark home cinema room throwing a
  bright cone of light through gentle haze onto a large blank white
  screen, dust motes drifting in the beam, the screen slowly filling with
  soft colorful abstract light, cinematic mood, no people, no text, no
  readable words". Raw generation archived in `clips_gen/`; converted to
  1280x720, 10 s, silent. text-baked: no.
- `clips/beat2..6.mp4` + `clips/portrait/beat1..6.mp4` — PROGRAMMATIC
  animated diagrams from `make_clips.py` (PIL, 15 fps, 10 s): DMD mirror
  grid flipping + spinning color wheel + sequential R/G/B flashes +
  rainbow fringe (beat 2); 3LCD prism recombination (beat 3); LCoS
  reflective chip + black-level bars (beat 4); UHP lamp-ageing curves +
  per-source gamut bars (beat 5); white 3,000 lm vs color 1,500 lm bar
  chart + RGBW wheel (beat 6); beam→screen diagram (portrait beat 1).
  All on-screen text is rendered by this code (localizable).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`, assembled at
  atempo 0.92, stereo 48 kHz.
- Series assets (shared, `../../episode/`): sting/outro MP4s (-48k
  stream-copy concat), cover `../../cover-page-image.png`.

## Build lineage (Nov 25–26, 2026)
The stock `build.py` (mirrors ep6) was interrupted twice by service
restarts; the build was completed via resume/fix passes, then a targeted
`rebuild_fix.py` pass fixed two layout defects found in frame-grab
verification (landscape beat 2 sequence box clipped at the frame bottom;
landscape beat 5 RGB-laser gamut row off-screen + label/bar overlap —
also fixed the portrait beat 5 bar offset). `fast_title.py` generated the
portrait title card with a cached-base shortcut that is pixel-identical
to build.py's per-frame rendering (only the brightness fade varies).
Final outputs were re-verified after the fix pass. `build.py` remains
the canonical from-scratch rebuild path.

## Outputs (out/)
- `ep11-projectors-episode-landscape.mp4` — 1280x720, 174.15 s
- `ep11-projectors-episode-portrait-native.mp4` — 720x1280, 174.15 s
- `-with-intro.mp4` (both orientations) — 182.69 s (sting 6 s + title 2.5 s)
- `-with-intro-outro.mp4` (both orientations) — 188.69 s (+ outro 6 s)
- EP_LABEL "EPISODE 11", EP_TITLE "Projectors Technology".
- Topic headers (~2.9 s, inside beat durations): "How a projector makes
  color", "DLP", "3LCD", "LCoS", "Light sources",
  "White vs color brightness". Portrait: NO persistent panel — the
  portrait-native visual fills the frame, header at beat start, burned-in
  .ass captions timed by word share.

## Verification (Nov 26, 2026)
- All 6 outputs: video duration == audio duration; audio stereo (2 ch),
  48 kHz; landscape 1280x720, portrait 720x1280.
- Volumedetect on landscape with-intro-outro, 6 s windows at 3/40/100/
  150/185 s: audio present in every window (mean −18.3/−33.1/−31.2/
  −32.9/−19.7 dB; no silence).
- Frame grabs viewed (verify/): landscape beat 2 at +4.2 s and +9.2 s
  into the beat (mirror-grid pattern and wheel position both change —
  the diagram itself animates); landscape beats 2 (fixed) and 5 (fixed);
  portrait beats 2, 5 (fixed) and 6. All labels in frame after the fix
  pass.
- Subtitles: 33 cues in each of en/fr/es/it/pt/zh/pa; every file parses,
  last cue ends at 174.13 s = plain-episode duration. Sentence counts
  asserted 1:1 across languages by make_subtitles.py.

## Known issues / imperfections
- Portrait beat 5: the "Laser-phosphor ≈ DCI-P3" row label is very
  slightly clipped by its bar ("P3" partly behind the bar start); the
  landscape version is clean. Left as-is.
- Portrait beat 2 and beat 6: in-diagram labels near the bottom
  ("R → G → B, in sequence", "RGBW wheel: white segment") sit close to
  the burned-in caption zone and can be partly overlapped by captions.
- Beat 2's rainbow-fringe inset is small (three thin RGB outlines).
- Narration loudness is modest (mean ≈ −32 dB in narration windows),
  consistent with the series TTS level in other episodes.

## Subtitle stats
- 33 cues/language × 7 languages (en + fr/es/it/pt/zh/pa machine drafts,
  native review recommended). Translated scripts: script.<lang>.md.

## Mac sync
- Synced Nov 26, 2026 to /Users/fcoulombe/src/ColorScienceBook/episodes/
  ep11-projectors/ (Mac was awake): script.md + 6 translated scripts,
  build.py, panels.py, make_clips.py, make_subtitles.py, rebuild_fix.py,
  fast_title.py, manifest.md, title-landscape/portrait.mp4, audio/ (6),
  clips/ (6) + clips/portrait/ (6), subtitles/ (7 SRTs), out/ (6 MP4s) —
  every files.write returned its byte count. Skipped intermediates:
  headers/, panels/ stills + .ass, out/seg + out/pseg, title_frames_*,
  verify/, clips_gen/, logs, __pycache__.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 16 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

## Nov 27, 2026 — Progressive reveal removed (Context.md standard #12)

make_clips.py rewritten in the Ep16 pattern: every information page is
complete from frame 1; the only timed motion besides genuine
demonstrations is a white highlight ring following the narration
(word-share sentence windows from panels.py NARR). All programmatic
clips re-rendered native 30 fps at FULL segment length (segment +
0.5 s, no looping) in both orientations. Beat 1 landscape is a
generated atmospheric clip (no programmatic content) and is untouched;
only its portrait variant is programmatic. Pre-fix clips preserved as
clips/beatN-pre-noreveal.bak.mp4 and clips/portrait/beatN-pre-noreveal.bak.mp4;
pre-fix script preserved as make_clips-pre-noreveal.py.bak.

| Beat | Timed-reveal elements found | Class | Outcome |
|---|---|---|---|
| 1 A projector throws light (portrait only) | "Chip? + light source?" gated at t > 7 s; screen color-fill sweep | (a) withheld / (b) demo | Questions present from frame 1 (moved onto the beam — the old spot struck through the PROJECTOR label) and ringed during sentences 2–4; screen fill kept — the picture forming IS the demonstration |
| 2 DLP | Rainbow fringe + label gated at t > 7.5 s — and drawn OFF-FRAME in portrait (by = 1290 in a 1280 frame, never visible) | (a) withheld | Fringe + label present from frame 1 in both orientations; portrait repositioned to the empty space right of the wheel (label set at 22 px so it fits its highlight ring inside the frame). Mirror flicker, wheel spin and sequential R→G→B flashes are the DLP mechanism itself — demonstrations, kept. Rings: mirror grid → wheel → flash screen → rainbow |
| 3 3LCD | Pixel-grid inset ("Pixel grid, up close") gated at t > 7.5 s | (a) withheld | Inset present from frame 1 in both orientations. Rings: prism → pixel inset. (Beams/panels/screen were already frame-1.) |
| 4 LCoS | Nothing withheld — chip, screen and final-state contrast bars were already complete from frame 1 | — | No reveal to remove. Rings added: chip → contrast bars (portrait also rings the "Best contrast" line, then the "Trade:" line) |
| 5 Light sources | Ageing curves drew on progressively (frac over t = 0.5–6.5 s); gamut bars staggered in (t−3.5−i×0.7); "RGB laser flaw: speckle" gated at t > 8.2 s | (a) withheld | Complete curves, all three gamut bars at final widths, and the speckle note present from frame 1. Rings: ageing chart → Laser-phosphor row → RGB laser row incl. speckle note |
| 6 White vs color brightness | Lumen bars grew from zero with labels riding the bar tops (u1/u2 eased growth); closing line "White brightness ≠ color brightness" gated at t > 7.5 s | (a) withheld | Bars at final heights with value labels in place from frame 1; closing line present from frame 1. RGBW wheel spin is a demonstration, kept. Rings: bars → wheel → bars → closing line |

- Plains rebuilt with build_umbrella.py (loudnorm chain untouched,
  narration and script.md untouched). Landscape: 187.221 s → 187.130 s
  (−91 ms total: the new segments sit within 15 ms of the build formula
  dur(audio)/0.92; beats 1/2/6 land ~30 ms — one frame — under the old
  segments, which had been assembled through xfade loop-join chains.
  Documented container/frame rounding, no content change.)
- Portrait: the pre-pass portrait plain on disk (174.154 s) was a STALE
  artifact of the retired build.py lineage — its segments did not match
  the current narration timing at all (one was unprobeable). The rebuild
  restores the portrait plain to the build formula: 187.134 s, every
  segment within 15 ms of dur(audio)/0.92. Narration audio is unchanged;
  this repairs the portrait cut to match the landscape cut's timing.
- Verified with frame grabs from the BUILT plains (verify/noreveal/,
  40+ frames: start / ring-window / end per beat, both orientations):
  every fixed page complete in its first frame; rings land on the
  element the narration is discussing (grid, wheel, flash, rainbow,
  prism, pixel inset, chip, contrast bars, ageing chart, laser rows,
  lumen bars, RGBW wheel, closing line all confirmed visually).
- The portrait beat-2 rainbow inset also resolves its old placement
  problem: it is no longer at/off the frame edge — it sits fully
  on-frame, right of the color wheel, clear of the caption band.
- Pre-existing cosmetics left as-is: the build's topic header briefly
  overlays ring tops at some segment starts (series-wide); portrait
  beat-5 "Laser-phosphor ≈ DCI-P3" label tail still clipped by its bar
  (known issue above); portrait bottom labels (beat-2 flash, beat-4
  trade line, beat-6 wheel) still sit near the burned-caption zone.
- The with-intro-outro files in out/ still wrap the previous plains;
  they regenerate on the next local build_all run.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-604, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 295.1° (accent lands at ~322.8° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (295.1°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Parked directions (owner, Nov 28, 2026 — for the future Ep11 rework; NOT yet commissioned)
- **Beat 2 (DLP) visual**: animate the single-chip DLP light path in the real physical order — lamp → spinning color wheel (beam visibly changes color per segment, R → G → B) → DMD chip (mirrors form each color's image in sync with the wheel segment) → lens → blank screen, where the red, green and blue images land on top of each other in rapid sequence and fuse into the full-color picture. Owner's original phrasing had the chip before the wheel; the wheel-before-chip order is the accurate one and was flagged to him openly (he asked for the stacking payoff visual, which is preserved exactly).
- **Beat 4 → beat 5 transition**: owner reports it is too abrupt, the sound almost gets cut off. Measured on the VM build: seg4's narration runs 0.10 s → 29.30 s of the 29.40 s segment (0.10 s tail) and seg5's narration starts at 0.12 s — ~0.22 s between the last LCoS syllable and "Now the light itself", vs ~0.45 s+ at the other beat joins. The beat-4 take (27.05 s raw) at atempo 0.92 nearly fills its segment. Fix when Ep11 is reworked: give beat 4 ~0.6–0.8 s of silence after the fitted narration before the segment ends, so the final word decays and there is a breath before beat 5. **DONE Nov 28, 2026** in the series beat-join audit pass (not waiting for the Ep11 rework): build_umbrella.py now carries TAIL_PAD {4: 0.700, 5: 0.456} — beat 5's join to beat 6 measured tight too (0.24 s air) and got the same treatment. See build-tools/beat-join-audit.md and the dated entry below.

## Nov 28, 2026 — beat-join tail fix (the parked LCoS → Light sources item, done)
Series beat-join audit (build-tools/beat-join-audit.md): beat 4 → beat 5 measured 0.00 s tail / 0.12 s air under the audit's uniform method (the earlier side-chat measurement read 0.10 s / 0.22 s with a different threshold — same conclusion). Beat 5 → beat 6 was also tight (0.24 s tail / 0.24 s air). Fix at the source: TAIL_PAD {4: 0.700, 5: 0.456} in build_umbrella.py (segment = fitted narration + pad, apad in the audio chain, loop_fc fills the visual; mid-beat title timing now uses the unpadded fit duration so titles do not drift). Verified on a VM partial build (EP_ONLY_BEATS=4,5): beat-4 tail 0.00 → 0.78 s (join air 0.12 → 0.90 s), beat-5 tail 0.24 → 0.71 s (join air 0.24 → 0.71 s). Subtitles probe the built segments for offsets, so the pads flow through on the next full build. Owner rebuild: clean_all + build_all ep11-projectors.

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py (renders both orientations)) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. Here the sentence windows existed ONLY to place the ring, so they were removed with it; nothing else in the file referenced them. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 60 frames compared (6 beats x 2 orientations; landscape beat 1 is the generated beam clip), 11 pixel-identical, max 5.61% (land beat 2 at 11.1 s, visually confirmed: the ring was the full-panel rectangle around the DMD mirror grid — grid, wheel, swatches and labels otherwise identical). Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

## Nov 28, 2026 — series reorder: this episode is now Episode 15 (was 11)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 125.1°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 15" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 1, 2026 — room-tone bed ported from Ep7 (apad dead-air joins fixed)
Port of Ep7's room-tone join fix (owner decision Dec 1, 2026: fix the unreleased apad episodes only; Ep3 shares the defect and stays exactly as published). build_umbrella.py now mixes a room-tone bed under every segment tail -- pink noise, low-passed at 9 kHz, gained to each beat's own fitted floor level, silent until 0.25 s before the fitted take ends, fading in under the decaying tail and continuing at floor level through the whole pad -- so a padded join no longer drops into apad's exact digital zeros while the narration's own pauses sit on a noise floor. The floor is probed through the beat's own fitted chain at the centres of its first substantial pauses (per-frame RMS scan, median of up to three; head probe only as fallback -- these takes fade in over ~20 ms of digital zero and most carry a breath before the first word, and peak-based silencedetect fragments the breathy pauses). Durations, TAIL_PAD values, captions, timings, narration and visuals unchanged. Verified on full VM builds through the production chain (landscape plain; same measurement as Ep7: exact-zero share of each join gap, longest zero run, gap RMS). Owner rebuild: clean_all + build_all (clean mandatory -- segments are cached; this build skips duration-matched segments).
Before: this episode's local plain (Nov 27) PREDATES the Nov 28 TAIL_PAD audit, so it masked the defect (joins 4/5 measured ~0.03 s gaps on it). The before numbers come from a pre-fix scratch build of the current builder, same chain with the bed removed: beat 4 -> 5: 73.4% exact zeros, longest zero run 0.683 s, gap RMS -61.5 dBFS; beat 5 -> 6: 44.8% zeros, 0.363 s run, -55.1 dBFS. Unpadded joins were 0% zeros.
After: every join 0.0% zeros, longest run 0.000 s; gap RMS -55.2 dBFS (beat 4 -> 5) and -53.5 dBFS (beat 5 -> 6), in line with the episode's own pause floor (unpadded joins -51.8...-55.4 dBFS).

Dec 1, 2026 — owner Mac rebuild verified: finals fresh 19:34 EST, 7 subtitle streams in both finals, plain duration 188.301 s (the +1.171 s vs the stale pre-audit VM plain is the Nov 28 TAIL_PAD audit, pads 0.700 + 0.456; the room-tone port itself changed no durations); landscape-final join beat 4 -> 5 measured 6.7% exact-zero share (scattered AAC samples, no dead-air stretch), longest zero run 0.039 s (was 0.683 s), gap RMS -56.6 dBFS.

## Dec 6, 2026 — Folder renamed

Folder renamed ep25-projectors → ep26-projectors so the folder slug matches the episode number (Ep26), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 7 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).

## Cinematic plate — beat 3 (Dec 17, 2026)

Following the Ep20/Ep28 precedent (owner ruling: generated cinematic footage first, diagrams only for genuinely diagrammatic subjects), the owner-approved prism proof (generated Dec 15, 2026; approved as-is Dec 17, 2026 — its stylised red beam, angling down through the prism base rather than fanning with the other beams, was flagged to the owner and approved anyway; the plate was NOT re-generated or fixed) now carries beat 3 (3LCD). The proof is copied into this episode's clips/ as `clips/plate-prism.mp4` (1280×720, 24 fps, 10 s, 7,542,704 B, byte-identical to the proof — a glass prism in a black studio, one white beam in, red/green/blue beams out). The plate plays slowed to 0.60× and ping-ponged to fill the beat (no loop join), read through a `PlateReader` (ffprobe-probed fps with fallback, ffmpeg rawvideo RGB24 pipe, sequential reads with a full-frame cache serving the ping-pong's backward pass — PIL + stdlib only, matching this episode's existing imports; no numpy). Programmatic overlays in a lower-frame stack carry the information, timed to the spoken words by word-share anchors of the fitted beat (this episode has no timings.json; panels.py's beat-3 narration is 79 spoken words over the 27.65 s fitted segment): "White light split into red, green and blue" (3.85 s, at "split"), "Each color through its own LCD panel" (6.30 s), "A prism recombines the three into one picture" (10.85 s, at "recombines"), "No rainbow effect" (18.20 s, at "rainbow"), "Color brightness = white brightness" (19.25 s) and the muted closing line "Trade-offs: softer blacks · a faint pixel grid up close" (24.50 s, at "pixel grid"). The build's own topic header carries the "3LCD" designation at the beat start. The drawn prism/panels/screen version is kept in make_clips.py as `_b3_diagram` (unused); its body is byte-identical to the old b3. Portrait derives from the same make_clips.py (there is no make_portrait_clips.py in this episode): the plate renders in the Ep20/Ep28 derivation geometry — blurred, darkened cover behind the plate fitted to width at y=437 — with the same overlay stack, so portrait and landscape carry the same content. Beats 1, 2, 4, 5, 6 are untouched (diff against the pre-wiring backup: the only removed lines in the whole file are the PIL import line — extended with ImageFilter — the old `def b3` line, and the render dispatch line, which now passes the frame to beat 3 only); the brightness charts (beats 5/6) stay diagrammatic, as ruled. No narration, timing, or duration changes. Verified on the VM: re-rendered clips/beat3.mp4 (2,829,609 B) and clips/portrait/beat3.mp4 (1,850,532 B), both 28.167 s (segment + 0.5 s headroom, as before); full-episode test build with the production segment recipes + join in ~/workspace/ep27-projectors-testCINE/ — plains 188.301 s in both orientations, with-intro-outro 205.333 s in both orientations, exactly the established episode duration (205.33 s); frame-checked at plate start/mid/end and at the overlay moments in both orientations, from the raw clips and from the built segments (verify-cine/ in this folder, verify/ in the test folder): plate reads correctly, overlays legible and correctly capitalized, the "3LCD" header sits clean over the plate, portrait captions clear the overlay stack, no leftover diagram elements in the plate span, no clipping. Production finals rebuild on the Mac with the standard clean+build block (not handed over with this wiring).

## Dec 19, 2026 — Renumbered: Episode 27 → Episode 26

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so Projectors is now Episode 26. Folder renamed
ep27-projectors → ep26-projectors (two-phase rename); in-folder
slug references updated throughout, and the drawn corner label
now reads "Episode 26 · Projectors Technology". Intro and outro
cards regenerated at the new number's golden-angle hue, 197.7°
(was 335.2° at Episode 27). Rebuilt on the VM the same day
(owner away from his Mac; VM builds authorized for now):
landscape 205.333 s, portrait 205.333 s — the established total;
7 subtitle tracks (single Portuguese, no Hindi). Earlier entries
in this manifest keep the old number/slug as written at the time.

## Dec 21, 2026 — Renumbered: Episode 23 → Episode 25 (04:46 EST rulings)

François moved Screens (and CRT, glued to it) BEFORE the projector family: Screens is now Episode 23, CRT Episode 24, and this survey is Episode 25; the family runs Projectors 25, DLP 26, 3LCD 27, LCoS 28. Card hue is now 60.2° (was 222.7° at Episode 23). Intro and outro cards regenerated from build-tools/sections.json and verified from the rendered landscape frames (title "Projectors Technology", green accent at the new hue); card files only — no re-join, no narration change. The script was read for positional references: it contains none (no "next episode", no ordering claims), so nothing is flagged. Publishing assets re-extracted as ep25-youtube-thumbnail.png and ep25-reel-cover-introcard.png. Earlier entries in this manifest keep the old number as written at the time.

## Dec 21, 2026 — Renumbered: Episode 25 → Episode 31 (04:56 EST split)

François split "Displays and Projectors" into two sections: Screens (22–30) and Projectors (31–34). This survey now OPENS the Projectors section at Episode 31 (the entry above, written an hour earlier under the 04:46 EST reorder, is superseded). Card hue is now 165.2° (was 60.2° at Episode 25). Intro and outro cards regenerated from build-tools/sections.json and verified from the rendered landscape frame (title "Projectors Technology", cyan accent at the new hue); card files only — no re-join, no narration change. The script contains no positional references (verified in the 04:46 pass), so nothing is flagged. Publishing assets re-extracted as ep31-youtube-thumbnail.png and ep31-reel-cover-introcard.png; the ep25 asset pair was removed. Earlier entries in this manifest keep the old numbers as written at the time.
