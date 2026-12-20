# Episode 25 — How does paint work? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py`, then `python3 build.py`, then
`python3 make_subtitles.py` here to rebuild everything into `out/` and
`subtitles/`. (build.py has resume support: finished segments in
out/seg and out/pseg are kept, so an interrupted build can be re-run.)

## SOURCE QUALITY — READ FIRST

**The Paint tab of the manuscript contains NO paint-specific research of
its own.** It carries the heading "Episode 17: How does paint work?" but
nothing on pigment chemistry, binders, artist primaries / RYB, or paint
mixing beyond the general subtractive material. This episode is built
ONLY from the paint-relevant subtractive cluster extracted in source.md:

- Subtractive Color (incl. the passage noting that painting works by
  successive layers, and that predicting realistic results — blue and
  yellow producing green instead of gray — requires Kubelka–Munk theory)
- CMYK (subtractive printing model; black / key plate added because it
  reduces ink consumption and produces more consistent dark tones)
- Cyan (490–520 nm), Magenta (midway between blue and red; printer's
  magenta is redder), Yellow (575–585 nm), Black (absence / complete
  absorption of visible light; achromatic, without chroma)

No paint facts were invented to fill the episode: no pigment chemistry,
no binders, no RYB history. Narration is 372 words, 6 beats — the length
this material supports.

## Inputs
- `source.md` — the extracted source cluster (do not edit).
- `script.md` — narration per beat (the source of truth for words),
  paraphrasing source.md. Voice: Helio (avocado_v2:MAI_03) via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`, assembled at
  atempo 0.92. "C M Y K" spaced for TTS; panels.py DISPLAY carries the
  caption version.
- `clips/beatN.mp4` — 100% PROGRAMMATIC clips (1280x720, 10 s, 15 fps
  PIL frames → ffmpeg), drawn by `make_clips.py`. No generated video was
  used (the brief allowed up to 8; none was needed — every visual is a
  computed diagram). Beat → visual:
  1. White spectrum bar → one red paint layer (partially absorbing
     medium) → transmitted spectrum reduced to the red band.
  2. Red-paint reflectance curve drawn strip-by-strip over a wavelength
     axis (400–700 nm): ABSORBED (non-red) vs REFLECTED (red band);
     swatch turns red as the curve completes.
  3. Filter stack: white light → after YELLOW layer (blue gone) → after
     BLUE layer (red gone too) → only the shared GREEN band remains;
     grabs at 3.5 s and 8.5 s verified (verify/beat3-3.5.png,
     verify/beat3-8.5.png).
  4. Ideal multiply prediction collapsing toward grey ("?") vs a real
     blue+yellow mixture coming out green; Kubelka–Munk named as the
     more complex model the source requires.
  5. Ink-coverage bars: C/M/Y at 100% each = 300% ink, muddy blurred
     "Aa" swatch, vs K at 100% with crisp "Aa" — plus a CMY overlap
     diagram computed with true per-channel multiply
     (ImageChops.multiply; the code asserts the centre pixel is
     (0,0,0) BLACK — the standing project rule after a generated Venn
     got its overlaps wrong; pairwise overlaps also correct:
     C×M blue, C×Y green, M×Y red).
  6. The three filters as colours: cyan absorbs red / reflects
     490–520 nm; magenta absorbs green, midway between blue and red,
     printer's redder; yellow absorbs blue / 575–585 nm band; black =
     total absorption, achromatic endpoint. Spectrum mini-bars per row.
  All spectrum bars are computed wavelength-by-wavelength from
  transmittance functions in make_clips.py — never drawn by eye.
- `audio/beatN.mp3` — TTS narration, archived (voice renders vary).
- Series assets (shared, `../../episode/`): sting/outro MP4s (48 kHz
  stream-copy concat), cover `../../cover-page-image.png`.

## Build (build.py)
Mirror of ep1-intro/build.py + ep6 header pattern:
1. Per beat: loop clip to narration length, narration atempo 0.92,
   stereo 48 kHz, programmatic topic-header overlay (~2.9 s, inside the
   beat's duration; headers/ in both orientations). Headers:
   "Subtractive colour", "One layer of paint", "Mixing layers",
   "Kubelka–Munk", "CMYK", "Cyan, magenta, yellow, black".
2. Concat → plain landscape; portrait = blurred/darkened full-frame fill
   behind the full-width segment (NO persistent panel), header briefly
   at beat start, burned-in .ass captions timed by word share
   (panels.py).
3. Title card (2.5 s, EPISODE 17 / "How does paint work?") + shared
   sting/outro → with-intro and with-intro-outro versions.

## Outputs (out/)
- ep17-paint-episode-landscape.mp4 — 151.29 s (2:31)
- ep17-paint-episode-landscape-with-intro.mp4 — 159.82 s
- ep17-paint-episode-landscape-with-intro-outro.mp4 — 165.82 s
- ep17-paint-episode-portrait-native.mp4 — 151.29 s
- ep17-paint-episode-portrait-native-with-intro.mp4 — 159.82 s
- ep17-paint-episode-portrait-native-with-intro-outro.mp4 — 165.82 s

## Verification (Nov 25, 2026)
- Durations: video ≈ audio on checked outputs (landscape plain
  151.267 v / 151.256 a; portrait with-intro-outro 165.802 v /
  165.823 a). All outputs stereo, 2 channels, 48 kHz.
- Volumedetect on landscape with-intro-outro, windows 0–12 s /
  60–75 s / 155–165.8 s: mean −17.8 / −31.2 / −18.8 dB — no silence.
- Frame grabs VIEWED: clip frames for all 6 beats (verify/), incl. two
  grabs ~5 s apart in the filter-stack beat (3.5 s vs 8.5 s — spectrum
  shrinks stepwise, green band remains); final-output grabs in both
  orientations (landscape beat 1 header + beat 5; portrait beats 3, 5,
  6 — CMY multiply centre reads black in portrait too).
- Subtitles: 33 cues × 7 languages (en/fr/es/it/pt/zh/pa), all SRTs
  parse, identical cue counts, last cue ends 00:02:31,267 in every
  language. script.<lang>.md written for the 6 translations
  (machine-draft header; sentence-aligned 1:1).

## Known issues / imperfections
- Beat 1's clip carries its own "ADDITIVE / SUBTRACTIVE" text lines at
  the top of the frame; the centred topic header covers them for its
  ~2.9 s, after which they are visible for the rest of the beat.
- The 10 s clips loop under longer beats (series-standard), so beat 6's
  row-reveal animation restarts roughly every 10 s within its 31.5 s
  beat; a grab exactly at a loop restart shows a near-empty frame for a
  fraction of a second.
- Beat 6's cyan mini-bar shows only the narrow 490–520 nm band bright,
  exactly as the source states it; real cyan ink reflects more broadly,
  but the source gives no other band, so none was drawn.
- Beat 4's "ideal multiply points at grey" bar is a schematic of the
  source's caveat (the ideal model cannot predict the realistic green),
  not a computed spectral product.
- Translations are machine drafts — native review recommended before
  publishing (per files/i18n/README.md), especially pa.
- Build history: two build runs were killed mid-segment by runtime
  restarts under heavy parallel CPU contention (other episodes building
  simultaneously); a truncated seg5.mp4 from the first kill was caught
  in verification (moov atom missing), deleted, and rebuilt — final
  outputs verified complete as above.

## Mac sync
Synced Nov 25, 2026 (Mac online) to
/Users/fcoulombe/src/ColorScienceBook/episodes/ep17-paint/ — scripts
(en + 6 languages), source.md, panels.py, make_clips.py,
make_subtitles.py, build.py, manifest.md, clips/, audio/, subtitles/,
title cards and all 6 outputs in out/. Intermediates skipped
(frames_anim/, title_frames_*, headers/, panels/, out/seg, out/pseg,
verify/, stills/).

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 32 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

- No-progressive-reveal pass (Nov 27, 2026, visual standard 12; owner decision "fix them all"): make_clips.py rewritten on the Ep16 pattern — every page complete from frame 1, a white highlight ring following the narration sentence by sentence (word-share windows from panels.py NARR), genuine demonstrations kept. Clips now render at native 30 fps (standard 10 — this episode still rendered at 15 fps) at FULL segment length, so the build never loops them; the old known-issue above (beat 6's loop restart showing a near-empty frame) is thereby retired. Narration, script.md and subtitles untouched; the loudnorm chain in build_umbrella.py untouched. Per-beat audit:

  | Beat | Was | Class | Now |
  |---|---|---|---|
  | 1 | Paint layer faded in 1.2–3.2 s (alpha ramp); closing caption + swatch only at t > 5.2 s | (a) withheld | Layer at full strength and caption + swatch from frame 1. (b) The output spectrum's blend to its filtered state KEPT as the demonstration — the filtering IS the concept — re-timed to the filtering sentences (4–5); ring walks white bar → layer → output bar → caption |
  | 2 | Reflectance curve drawn strip-by-strip 0.8–6.3 s; REFLECTED box only at t > 4.2 s; swatch coloured in with the draw; closing line only at t > 7.0 s | (a) withheld | Whole curve + filled spectrum, both boxes, red swatch and closing line from frame 1; ring: ABSORBED → REFLECTED → swatch |
  | 3 | Rows 2 and 3 blended in from dim at 2.2 s / 4.6 s; both closing lines only at t > 6.6 s | (a) withheld | All three spectrum rows at final state and both closing lines from frame 1; ring follows the layer stack in narration order |
  | 4 | Ideal bar blended toward grey 1.0–4.0 s; "Simple multiplying points at grey…" + "?" only at t > 3.4 s; "…and comes out green" only at t > 5.2 s; whole Kubelka–Munk block only at t > 4.6 s | (a) withheld | Bar at its final grey state, both texts and the full KUBELKA–MUNK block from frame 1. (b) The blue/yellow blob merge KEPT as the demonstration, re-timed to the sentence that states the real outcome, then held merged; ring: mixture → KM block → closing line |
  | 5 | C/M/Y bars filled staggered (0.5/1.4/2.3 s + 1.4 s each); "= 300% ink" + muddy swatch only at t > 3.4 s; whole K section gated at t > 5.0 s with its bar filling 5.2–6.6 s | (a) withheld | All bars at 100%, the 300% line + muddy swatch, the complete K section and the closing line from frame 1 (the CMY multiply overlap was already static); ring: ink bars → overlap → K section → muddy swatch |
  | 6 | The four catalogue rows popped in staggered at 0.4/2.9/5.4/7.9 s, each blending from dim — a summary table revealed row by row (and re-revealed at every 10 s loop restart) | (a) withheld | All four rows complete from frame 1, fully static; ring follows the rows in narration order (cyan → magenta → yellow → black) |

  Verification: clips re-rendered at 30 fps, full segment length + 0.5 s headroom (27.93 / 22.73 / 24.17 / 23.23 / 31.17 / 33.71 s). Plains rebuilt with build_umbrella.py: **159.988 s landscape / 160.054 s portrait** (portrait +66 ms = concat/AAC rounding across the six portrait segments, the class documented on Ep8). IMPORTANT on the baseline: the plains previously on disk in this folder (151.288 s) were a STALE pre-Umbrella build — build.py segments from the old audio/ takes (Nov 26, 01:50–04:10, before the Umbrella re-voice existed); their segments were deleted so build_umbrella rebuilt from audio-umbrella/, and the new segment durations (27.443 / 22.233 / 23.667 / 22.748 / 30.667 / 33.209) match the narration takes at atempo 0.92 exactly. The with-intro / with-intro-outro files in out/ still contain the previous plains — they regenerate via join_umbrella on the next build_all. 36 frame grabs (start/mid/end × 6 beats × 2 orientations) from the BUILT plains in verify/noreveal/, visually checked: every page complete in its first frame, rings land on the element the narration is discussing, beat 1's blend and beat 4's merge play over the readable pages, portrait mids show the ring + burned captions in the letterboxed frame. Three ring boxes were widened after the first grab review so no ring strikes through text or clips a blob (beat 4 mixture + KM rings, beat 5 ink-bars ring, beat 6 row rings). Pre-pass clips preserved as beatN-pre-noreveal.bak.mp4, pre-pass script as make_clips-pre-noreveal.py.bak.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-592, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 40.1° (accent lands at ~70.6° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (40.1°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — beat-join tail fix (series audit)
Series beat-join audit (build-tools/beat-join-audit.md) found two tight joins: beat 1 → 2 (tail 0.32 s, air 0.32 s) and beat 4 → 5 (tail 0.28 s, air 0.28 s). Fix at the source: TAIL_PAD {1: 0.377, 4: 0.417} in build_umbrella.py (segment = fitted narration + pad, apad in the audio chain, loop_fc fills the visual). Verified on a VM test build (padded segments force-rendered past this episode's segment-skip cache): tails 0.32 → 0.71 s and 0.28 → 0.70 s; join air 0.32 → 0.71 s and 0.28 → 0.70 s. Subtitles probe the built segments for offsets. Owner rebuild: clean_all + build_all ep17-paint (clean is mandatory — this build skips cached segments).

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py (portrait is derived from the landscape segments inside build_umbrella.py)) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. The sentence windows were KEPT — beat 1's blend and beat 4's blob merge read them directly; only active(), the ring definition and its call sites were removed. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 30 frames compared (6 beats, landscape), 5 pixel-identical, max 1.65%. Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

## Dec 1, 2026 — room-tone bed ported from Ep7 (apad dead-air joins fixed)
Port of Ep7's room-tone join fix (owner decision Dec 1, 2026: fix the unreleased apad episodes only; Ep3 shares the defect and stays exactly as published). build_umbrella.py now mixes a room-tone bed under every segment tail -- pink noise, low-passed at 9 kHz, gained to each beat's own fitted floor level, silent until 0.25 s before the fitted take ends, fading in under the decaying tail and continuing at floor level through the whole pad -- so a padded join no longer drops into apad's exact digital zeros while the narration's own pauses sit on a noise floor. The floor is probed through the beat's own fitted chain at the centres of its first substantial pauses (per-frame RMS scan, median of up to three; head probe only as fallback -- these takes fade in over ~20 ms of digital zero and most carry a breath before the first word, and peak-based silencedetect fragments the breathy pauses). Durations, TAIL_PAD values, captions, timings, narration and visuals unchanged. Verified on full VM builds through the production chain (landscape plain; same measurement as Ep7: exact-zero share of each join gap, longest zero run, gap RMS). Owner rebuild: clean_all + build_all (clean mandatory -- segments are cached; this build skips duration-matched segments).
Before (Nov 29 local plain): padded joins beat 1 -> 2: 36.4% exact zeros, longest zero run 0.299 s, gap RMS -57.1 dBFS; beat 4 -> 5: 45.3% zeros, 0.363 s run, -59.9 dBFS. Unpadded joins were 0% zeros.
After: every join 0.0% zeros, longest run 0.000 s; gap RMS -54.5 dBFS (beat 1 -> 2) and -57.0 dBFS (beat 4 -> 5), in line with the episode's own pause floor.
Probe note (why the RMS scan): beat 1 defeated both simpler probes -- its head carries a breath that reads ~21 dB over the floor, and silencedetect (peak-based) finds no qualifying pause in the fitted take at all because breath peaks fragment every pause, so the bed initially landed ~7 dB hot (join gap -47.3 dBFS vs the beat's own pauses at -51...-53 dBFS). The per-frame RMS scan finds beat 1's pauses at -54.0...-55.9 dBFS and the bed now sits at that floor. One more quirk kept from the port: beat 2's raw pauses contain near-digital-silence centres (-132.9 dB quietest 0.3 s), so pause probes under -85 dBFS are rejected rather than trusted.

Dec 1, 2026 — owner Mac rebuild verified: finals fresh 19:37 EST, 7 subtitle streams in both finals, plain duration 160.797 s (unchanged vs pre-fix baseline); landscape-final join beat 1 -> 2 measured 8.1% exact-zero share (scattered AAC samples, no dead-air stretch), longest zero run 0.028 s (was 0.299 s), gap RMS -54.2 dBFS.

## Dec 6, 2026 — Folder renamed

Folder renamed ep27-paint → ep28-paint so the folder slug matches the episode number (Ep28), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 4 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).


## Cinematic plate — beat 3 (Dec 14, 2026)

Following the Ep20 precedent (owner ruling: generated cinematic footage first, diagrams only for genuinely diagrammatic subjects), beat 3 now leads with a generated plate, `clips/plate-paint.mp4` (1280×720, 24 fps, 10 s — blue and yellow paint pouring and mixing, green blooming at the seam), for the span of the mixing sentences (1–3, t = 0–13.05 in the clip). The plate's pour/merge span (source 0–7.6 s) is slowed to fill exactly those sentences, so the green bloom completes as "blue plus yellow makes green" lands. Overlays on the existing sentence cues: headline "Mixing paint means stacking filters" (from sentence 1) and subline "Blue + yellow = green" (from sentence 3), white on the standard feathered gradient band. At sentence 4 ("The blue layer removes one part of the spectrum") the beat crossfades (0.5 s) to the original computed spectrum-stack diagram, which is unchanged — the spectrum content is the explanation for sentences 4–6. All other beats are untouched; no narration, timing, or duration changes (segment durations and the episode's 177.83 s total unchanged). Implementation mirrors Ep20: a `PlateReader` (ffprobe-probed fps, ffmpeg rawvideo pipe, PIL + numpy + stdlib only) plus `text_a`/`paste_alpha`/`BAND` helpers in make_clips.py; the old diagram draw function is kept as `_b3_diagram`. Verified on the VM: re-rendered clips/beat3.mp4 (24.17 s incl. the standard +0.5 s pad, 2,331,418 B) frame-checked at the pour (t=2), the mix with both overlays (t=10), the crossfade (t=13.3), and the diagram (t=18); full-episode test segments built with the production recipes to ~/workspace/ep29-paint-testCINE/ (landscape plain 160.797 s, portrait plain 160.821 s — segment sums, cards/sting excluded as in production plains) and frame-checked (beat-3 plate + overlay in both orientations; beat-5 CMYK diagram unchanged). Production finals rebuild on the Mac with the standard clean+build block.

## Dec 19, 2026 — Renumbered: Episode 29 → Episode 28

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so Paint is now Episode 28. Folder renamed
ep29-paint → ep28-paint (two-phase rename); in-folder slug
references updated throughout, and the drawn corner label now
reads "Episode 28 · How does paint work?". Intro and outro cards
regenerated at the new number's golden-angle hue, 112.7° (was
250.2° at Episode 29). Rebuilt on the VM the same day (owner away
from his Mac; VM builds authorized for now): landscape 177.836 s,
portrait 177.836 s — the established total; 7 subtitle tracks
(single Portuguese, no Hindi). Earlier entries in this manifest
keep the old number/slug as written at the time.
