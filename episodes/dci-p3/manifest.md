# Episode 12 — What is DCI-P3? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py && python3 make_portrait_clips.py` then
`python3 build.py` here to rebuild every output into `out/`.
(See "Build history" below for the resume scripts used in this session.)

## Inputs
- `source.md` — the Doc's "DCI-P3" tab, verbatim: TWO sentences.
- `script.md` — narration per beat (142 words, 3 beats), the source of
  truth for words. Spaced spellings for TTS ("D C I P three");
  `panels.py` DISPLAY restores written spellings for captions.
- `clips/beatN.mp4` + `clips/portrait/beatN.mp4` — ALL PROGRAMMATIC
  (PIL animation → ffmpeg, `make_clips.py` / `make_portrait_clips.py`),
  1280x720 / 720x1280, 10 s each. No generated video. Beat assignments:
  1 → chromaticity diagram (sRGB triangle draws, then the larger P3
  triangle draws around it, vertices labelled with coordinates);
  2 → cinema-screen → phone/laptop lineage, the same P3 triangle
  carried over; 3 → yardstick coverage bars vs the P3 = 100% line
  (laser-phosphor ≈ P3 cap, QLED = P3 reached, Dolby Vision ≥ 99% P3).
- `audio/beatN.mp3` — TTS narration, voice avocado_v2:MAI_03, via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03 --output … --text …`.
  Raw durations 17.76 / 15.89 / 17.71 s; at atempo 0.92 the beats run
  19.33 / 17.30 / 19.27 s.
- Series assets (shared, `../../episode/`): sting/outro MP4s (48 kHz
  versions via stream-copy concat), cover `../../cover-page-image.png`.
- Topic headers (in build.py, ~2.9 s at each beat start, inside the beat
  durations, both orientations): "DCI-P3", "Display P3",
  "The wide-gamut yardstick".
- Portrait (owner pattern): NO persistent panel — the portrait-native
  visual fills the 720x1280 frame, header briefly at beat start,
  burned-in .ass captions timed by word share (panels.py).

## Outputs (out/)
- `ep15-dci-p3-episode-landscape.mp4` — 55.92 s (plain)
- `ep15-dci-p3-episode-landscape-with-intro.mp4` — 64.46 s
- `ep15-dci-p3-episode-landscape-with-intro-outro.mp4` — 70.46 s
- `ep15-dci-p3-episode-portrait-native.mp4` — 55.92 s
- `ep15-dci-p3-episode-portrait-native-with-intro.mp4` — 64.46 s
- `ep15-dci-p3-episode-portrait-native-with-intro-outro.mp4` — 70.46 s
All: stereo, 48 kHz, video duration == audio duration (±0.02 s).

## SOURCE QUALITY (honest-short-episode note)
- The manuscript source for this episode is EXTREMELY THIN: the entire
  "DCI-P3" tab is two sentences (DCI-P3 introduced 2005 by Digital
  Cinema Initiatives as part of the DCDM theatrical-distribution
  specification; Display P3 is Apple's variant for wide-gamut Apple
  displays). Per the owner's instruction the episode is SHORT by design
  (~56 s, 142 words) — the material was NOT padded.
- Beat 3 is grounded ONLY in cross-references inside the same
  manuscript: laser-phosphor projectors "typically tops out around
  DCI-P3" (episodes/ep11-projectors/source.md), QLED "can hit DCI-P3
  easily" (episodes/ep12-screens/source.md), Dolby Vision mastering
  displays require "Color gamut: at least 99% of P3"
  (episodes/ep16-hdr/source.md).
- DIAGRAM DATA ONLY: the chromaticity coordinates come from the
  Wikipedia article the source tab itself links
  (https://en.wikipedia.org/wiki/DCI-P3, fetched Nov 25, 2026):
  DCI-P3 primaries R (0.680, 0.320), G (0.265, 0.690), B (0.150, 0.060);
  Display P3 uses the D65 white point (0.3127, 0.3290). On screen the
  coordinates are labelled rounded to 2 dp: R (0.68, 0.32),
  G (0.27, 0.69), B (0.15, 0.06). No other external facts are used
  anywhere in the narration or visuals.

## Subtitles
`make_subtitles.py` — sentence-aligned 1:1 translations (machine draft,
header in each file; glossary terms per files/i18n/glossary.md).
11 cues in EVERY language; last cue ends 00:00:55,900 = plain runtime.
- `subtitles/ep15-dci-p3.{en,fr,es,it,pt,zh,pa}.srt` (7 files, verified
  parse + counts + last-cue in this session)
- `script.{fr,es,it,pt,zh,pa}.md` alongside script.md.

## Verification (this session)
- ffprobe on all 6 outputs: correct dimensions (1280x720 / 720x1280),
  audio 2 ch / 48000 Hz, video ≈ audio duration on every file.
- silencedetect (-50 dB, ≥0.8 s) on both with-intro-outro files: the
  ONLY silent span is 5.98–8.72 s — the sting fade tail + the 2.5 s
  silent title card, which is the series' by-design title (same in
  Episodes 1/6). No silence in narration or outro. volumedetect:
  mean −22.7 dB, max −4.0 dB (both orientations).
- Frame grabs VIEWED (verify/): landscape + portrait, beats 1–3,
  including two grabs ~5 s apart in the triangle beat (4 s: sRGB only,
  P3 starting; 9 s: full P3 triangle with coordinate labels) and the
  title card ("EPISODE 15 — What is DCI-P3?").

## Known issues / imperfections
- Portrait beat 1: at ~9 s the bottom caption line briefly overlaps the
  on-screen line "same idea — much more color". Readable, not fixed.
- Portrait beat 1: the R (0.68, 0.32) label's closing parenthesis is
  grazed by the sRGB vertex dot. Readable.
- Landscape beat 3: the bar notes ("tops out ≈ P3" etc.) sit tight
  under each bar, just above the next row's label. Readable.
- Burned-in portrait captions mirror the spoken wording for numbers
  ("two thousand five") while acronyms are restored (DCI-P3, D65,
  99 percent) — same convention as Episodes 1/6. The sidecar SRTs use
  the written forms (2005, 99 percent / localized equivalents).
- On-screen diagram text is English (series convention: text lives in
  script/captions for localization; diagram labels are data values).

## Build history (this session)
Heavy multi-episode CPU contention on the VM made encodes very slow.
`build.py` was SIGTERM-killed after the plain landscape + portrait
outputs completed; the remaining stages were finished with
`finish_build.py` (title cards + joins; build.py also got an
output-identical title-base cache patch). Frame review then found two
defects — the .ass Style in panels.py was missing its Alignment field
(captions rendered at the TOP of the portrait frame) and the landscape
beat-2 "white point D65" label ran off the right edge — fixed in
panels.py / make_clips.py / make_portrait_clips.py and rebuilt via
`rebuild2.py`; a service restart killed that run after pseg1 (leaving
it corrupt, no moov atom), so `rebuild2b.py` / `rebuild2c.py` resumed
the remaining stages. All resume scripts are kept in this folder;
`python3 build.py` alone remains the clean from-scratch path.

## EXPANSION — Nov 26–27, 2026 (DCI-P3 vs Display P3)
Owner request (Nov 26, 2026): "give more info about DCI-P3 vs Display P3."
The episode is now FOUR beats; sections above describe the pre-expansion
3-beat build where they differ.
- Beat 2 (Display P3) rewritten/expanded: same primaries repackaged as an
  ordinary RGB display space, D65 white, sRGB transfer curve; Apple 2015
  (iMac/iPhone); SMPTE EG 432-1; "the P3 spec sheets mean".
- NEW Beat 3 — "Same triangle, different white": identical gamut triangle
  (same primaries), differences = white point (DCI theater white
  (0.314, 0.351), greener, vs D65), transfer (gamma 2.6, dark theater,
  48 cd/m², 12-bit X′Y′Z′ in a DCP vs sRGB curve at screen brightness),
  and the mix-up consequence (whites shift, midtone contrast changes).
  No coordinate decimals in the narration (owner's Ep8 ruling) — the
  numbers are on screen in the diagram/spec chips.
- Old beat 3 (yardstick) is now beat 4, narration and clip unchanged.
- Narration: beats 2–3 recorded fresh with Rueful Umbrella
  (avocado_v2:vd2_somber_umbrella); raw 30.77 s / 51.07 s, no silences
  ≥1.0 s at −45 dB, pace ~179 / ~150 wpm (no dragged takes). Segments
  21.67 / 33.43 / 55.50 / 22.10 s; plains 132.72 s landscape /
  132.73 s portrait (was 62.45 s); with-intro 142.7 s; with-intro-outro
  148.7 s. All stereo 48 kHz, video ≈ audio duration.
- Clips: beats 2–3 re-rendered PROGRAMMATIC at native 30 fps for the
  FULL segment length (no looping) — beat 2 keeps the cinema → phone/
  laptop story and adds the sRGB curve sketch, the SMPTE EG 432-1 chip
  and "The P3 on the spec sheet"; beat 3 is new (one triangle drawn
  twice on the same outline, both white points plotted + magnified
  inset, spec table White point / Transfer / Lives in). Beats 1 and 4
  keep their original 10 s renders. On-screen text follows the
  sentence-case standard (Context.md #11).
- Subtitles regenerated: 21 cues in EVERY language (was 11), last cue
  ends 00:02:12,700 = plain runtime; no coordinate decimals in any SRT.
  Joined outputs embed the 7 mov_text tracks as before.
- Backups at the episode root: beat2.bak.mp3 (old beat-2 narration),
  beat3-yardstick.bak.mp3, beat2.bak.mp4 / beat2-portrait.bak.mp4,
  beat3-yardstick.bak.mp4 / beat3-yardstick-portrait.bak.mp4.
- Build note: the VM suffered repeated runtime restarts during the
  clip renders; frames were resumed from checkpoints (one zero-byte
  frame — landscape beat3 #1383 — was caught by duration check and
  re-rendered). Final clip durations verified: 10.0 / 34.03 / 56.10 /
  10.0 s in both orientations.
- Silence scan of the landscape with-intro-outro (−50 dB, ≥0.8 s):
  three ~1 s pauses, all natural inter-sentence gaps inside the
  UNCHANGED beats 1 and 4; none in the new beats, sting or outro.

## Mac sync
- SYNCED Nov 25, 2026 (device fc4c2e60…, Mac was online): 66 files to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep15-dci-p3/ — scripts
  (en + fr/es/it/pt/zh/pa), subtitles, audio, clips + portrait clips,
  headers, panels (.ass), titles, stills, all 6 outputs, verify grabs,
  build/resume scripts and this manifest. Every files.write returned a
  byte count matching the VM file. Skipped as intermediates: frames_anim/,
  frames_anim_portrait/, title_frames_*/, out/seg/, out/pseg/, concat
  lists, logs, __pycache__. (One transient failure — script.fr.md —
  succeeded on the single permitted retry.)

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 18 on-screen strings (make_clips.py + make_portrait_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.
- EXPANSION SYNC Nov 27, 2026 (device fc4c2e60…, Mac online): 60 files
  written for the 4-beat expansion — script.md + 6 translated scripts,
  panels.py, build_umbrella.py, make_clips.py, make_portrait_clips.py,
  make_subtitles.py, this manifest, audio-umbrella beats 2–4, all 8
  clips, panels/*.ass ×4, headers ×8, subtitles ×7, all 6 outputs,
  the 6 .bak backups and 5 v3 verify grabs. Every files.write returned
  a byte count matching the VM file. The Mac's local build can now
  reproduce the expanded episode from these inputs (plus the shared
  project assets and intro cards).

- Loudness normalization (Nov 27, 2026): build_umbrella.py patched with
  the series `loudnorm_fc()` helper (measured loudnorm + residual trim,
  −16 LUFS integrated / TP −1.5 dBTP) — the follow-up pass owed after
  the expansion. Verified on a VM rebuild: all 4 landscape segments at
  −15.98…−16.01 LUFS (portrait segments identical, audio reused),
  durations unchanged (132.73s landscape / 132.74s portrait format
  duration). Patched build_umbrella.py (15,055 B) synced to the Mac
  byte-verified. With this, the loudness rollout covers all 17 episodes.

- No progressive reveal (Nov 27, 2026, visual standard 12 — the Ep16
  treatment, approved series-wide by the owner): make_clips.py and
  make_portrait_clips.py rewritten so every page is COMPLETE from
  frame 1; the only emphasis motion is a highlight ring following the
  narration sentence by sentence (word-share windows from panels.NARR,
  the caption timing basis). Per-beat audit (both orientations):
  * Beat 1 — withheld → fixed: "sRGB" label (was t>1.0 s), P3
    coordinate labels + "DCI-P3" + Introduced/DCDM/Theatrical lines
    (t>6.4 s), closing line (t>8.2 s). Kept as demonstration: both
    triangle draw-ons. The clip is now a full-segment-length native
    30 fps render (was a 10 s / 15 fps loop unit), so the ring can
    follow the narration: heading → info lines → diagram.
  * Beat 2 — withheld → fixed: phone+laptop pop-in (t>6.8 s),
    "Display P3" + Apple/D65 labels (t>8.6 s), the sRGB curve sketch
    drawn progressively 11–16 s (now complete from frame 1, with a
    marker sweeping it during the transfer sentence — the Ep16 PQ
    pattern), "Spec — SMPTE EG 432-1" (t>19 s), portrait's combined
    transfer/spec line (t>0.55T), closing line (t>0.82T). Kept as
    demonstration: cinema triangle draw-on and the triangle travelling
    cinema → devices. Ring: devices → curve → labels → closing.
  * Beat 3 — withheld → fixed: space names (t>0.16T), white-point
    dots (t>0.22T), magnified inset + coordinate lines (t>0.26T),
    portrait white-point text block (t>0.36T), spec table rows /
    portrait chips appearing one by one (0.48/0.62/0.76T), closing
    line (t>0.90T). Kept as demonstration: both triangle draw-ons
    (the second outline landing exactly on the first IS the point).
    Ring: diagram → table → inset → Transfer row → Lives-in row →
    closing. Portrait draw order adjusted so the inset paints over
    the diagram ring's corner instead of the ring clipping its labels.
  * Beat 4 — withheld → fixed: bars grew staggered and each note
    appeared only when its bar finished (now bars at final value and
    notes present from frame 1 — the Ep16 beat-2 precedent), closing
    line (t>8.6 s). Now a full-length 30 fps render (was 10 s / 15 fps
    looped). Ring: title → row 0 → row 1 → row 2 → closing.
  Narration, script and subtitles UNCHANGED; build_umbrella.py and
  its loudnorm chain untouched. Plains rebuilt on the VM to verify:
  132.730664 s landscape / 132.743685 s portrait — identical to the
  pre-fix durations. All 8 clips are now full-length 30 fps
  (22.23 / 34.03 / 56.10 / 22.67 s). Frame grabs from the BUILT plains
  (start/mid/end × 4 beats × 2 orientations) in verify/noreveal/.
  Pre-fix clips backed up at the episode root as
  beatN.pre-noreveal.bak.mp4 / beatN-portrait.pre-noreveal.bak.mp4.
  Known pre-existing cosmetic (unchanged, out of scope): in portrait
  beat 3 a two-line burned caption can touch the third chip line —
  same layout as the expansion build.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-524, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 125.1° (accent lands at ~152.7° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (125.1°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — beat-join tail fix (series audit)
Series beat-join audit (build-tools/beat-join-audit.md) found two tight joins: beat 1 → 2 (tail 0.14 s, air 0.24 s) and beat 2 → 3 (tail 0.30 s, air 0.30 s). Fix at the source: TAIL_PAD {1: 0.559, 2: 0.403} in build_umbrella.py (segment = fitted narration + pad, apad in the audio chain, loop_fc fills the visual). Verified on a VM test build: tails 0.14 → 0.68 s and 0.30 → 0.70 s; join air 0.24 → 0.78 s and 0.30 → 0.70 s; no tight joins remain. Subtitles probe the built segments for offsets. Owner rebuild: clean_all + build_all ep15-dci-p3.

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py + make_portrait_clips.py) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. Landscape keeps its sentence windows — beat 2's transfer-curve marker sweep reads them; the portrait windows existed only for the ring and were removed with it. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 40 frames compared (4 beats x 2 orientations), max 2.21% (land beat 4); no pixel-identical frames because every page animates, but all diffs are at ring scale. Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

## Nov 28, 2026 — series reorder: this episode is now Episode 9 (was 15)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 20.1°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 9" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 1, 2026 — room-tone bed ported from Ep7 (apad dead-air joins fixed)
Port of Ep7's room-tone join fix (owner decision Dec 1, 2026: fix the unreleased apad episodes only; Ep3 shares the defect and stays exactly as published). build_umbrella.py now mixes a room-tone bed under every segment tail -- pink noise, low-passed at 9 kHz, gained to each beat's own fitted floor level, silent until 0.25 s before the fitted take ends, fading in under the decaying tail and continuing at floor level through the whole pad -- so a padded join no longer drops into apad's exact digital zeros while the narration's own pauses sit on a noise floor. The floor is probed through the beat's own fitted chain at the centres of its first substantial pauses (per-frame RMS scan, median of up to three; head probe only as fallback -- these takes fade in over ~20 ms of digital zero and most carry a breath before the first word, and peak-based silencedetect fragments the breathy pauses). Durations, TAIL_PAD values, captions, timings, narration and visuals unchanged. Verified on full VM builds through the production chain (landscape plain; same measurement as Ep7: exact-zero share of each join gap, longest zero run, gap RMS). Owner rebuild: clean_all + build_all (clean mandatory -- segments are cached; this build skips duration-matched segments).
Before (Nov 27 local plain): padded joins beat 1 -> 2: 59.1% exact zeros, longest zero run 0.491 s, gap RMS -55.6 dBFS; beat 2 -> 3: 38.6% zeros, 0.320 s run, -57.9 dBFS. The unpadded join was 0% zeros.
After: every join 0.0% zeros, longest run 0.000 s; gap RMS -53.1 dBFS (beat 1 -> 2) and -53.6 dBFS (beat 2 -> 3), in line with the episode's own pause floor (unpadded join -54.1 dBFS).

Dec 1, 2026 — owner Mac rebuild verified: finals fresh 19:36 EST, 7 subtitle streams in both finals, plain duration 133.691 s (unchanged vs pre-fix baseline); landscape-final join beat 1 -> 2 measured 5.5% exact-zero share (scattered AAC samples, no dead-air stretch), longest zero run 0.011 s (was 0.491 s), gap RMS -54.4 dBFS.

## Dec 5, 2026 — staged UNLISTED on YouTube
Staged UNLISTED Dec 5, 2026 (~19:38 EST): https://youtu.be/zLcI36wwkS0 — publish pending the owner's go. Full package verified at staging: title and description verbatim (Previous → Episode 13, https://youtu.be/4804e7HVsd8), custom thumbnail (publishing/assets/ep14-youtube-thumbnail.png), 15 tags (core set + dci-p3, display p3, wide gamut, digital cinema, p3 color), category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published (EN + fr/es/it/pa/pt/zh — Portuguese a SINGLE unsplit track, uploaded as Portuguese (Brazil); no Hindi track, owner's call still open). The upload copy is the owner's Mac landscape final from his Dec 5, 2026 rebuild (clean + build, SUMMARY OK; 150.73 s, 7 subtitle streams), which carries the Dec 5, 2026 standard-name chips audit fix (the X′Y′Z′ name chip in beat 3, both orientations). Feed launch stays Wed Jan 20, 2027.

## Dec 5, 2026 — beat-4 rework: Mac build verified + RE-STAGED UNLISTED
Beat-4 rework (owner ruling Dec 5, 2026 — no front-running unshipped topics: the laser-phosphor projector, Dolby Vision mastering / HDR and QLED screen examples are out; P3 is framed between the two triangles the series has already covered, sRGB inside it and Rec. 2020 well outside it; device-bars chart replaced by the nested-triangles scale in both orientations) built on the owner's Mac (clean + build, SUMMARY OK; finals 150.67 s both orientations, 7 subtitle streams; new beat 4: 22.04 s; cue counts en 37 · fr 32 · es 31 · it 30 · pa 31 · pt 30 · zh 29). RE-STAGED UNLISTED Dec 5, 2026: https://youtu.be/JSzSIY6jJZk — full package verified (title, description with the CORRECTED chapters 0:32 / 1:06 / 2:01 — the first staging's marks came from a stale segment basis, custom thumbnail, 15 tags, category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published and in the CC menu). The first staging https://youtu.be/zLcI36wwkS0 (old beat 4) was DELETED Dec 5, 2026 (verified gone). Publish pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — Pointer's gamut intro beat added (episode now 5 beats)
Owner decision (Dec 6, 2026, via the episodes side chat): a NEW opening beat, "Pointer's gamut", folds into Ep14 — no standalone Pointer episode. It frames the episode's un-asked question: why is P3's triangle that size? Michael R. Pointer (1980) measured the colors real surfaces actually reflect (diffuse reflection); that measured set is the yardstick every color space gets graded against, and the closing beat's "wide-gamut yardstick" line now lands on ground the intro lays. Figures (TFTCentral's calculations from Pointer's data, CIE 1931 xy — the diagram is named on screen and in the narration wherever a number appears): Pointer's gamut = 47.9% of all xy chromaticities; coverage OF Pointer's gamut — sRGB 69.4%, DCI-P3 86.9%, Rec. 2020 99.9% (the u'v' set 70.2 / 85.5 / 99.7 belongs to a different diagram and is never mixed in). Owner exclusions kept out as displays-episode material: the "no 3-real-primary space reaches 100% of Pointer / ≥4 primaries" point and the optimal-space / Rec.2020-primaries-from-Pointer story. The drawn region is Pointer's 32-point xy boundary (Pointer 1980 data via the colour library's CCS_POINTER_GAMUT_BOUNDARY; an area check against the episode's locus polygon reproduces the grades at 69.2 / 86.8 / 99.9 — the residual is locus sampling density; the published TFTCentral figures are the ones spoken and shown).

Production: narration recorded with Rueful Umbrella via the direct TTS route (umbrella_record.py's archive assertion blocks — audio/ holds 3 Helio takes vs 5 NARR beats; same voice, text taken programmatically from panels.NARR[0]). New beat 1 = 54.21 s (raw take 49.64 s, fitted 53.96 + TAIL_PAD 0.25 from its measured ~0.46 s fitted tail). The old beats 1–4 shifted down one — takes, clips, portrait clips and frame folders shifted; the pre-rework backup followed its take (audio-umbrella/beat5-pre-rework.bak.mp3); TAIL_PAD rekeyed so each pad follows its take ({1: 0.25, 2: 0.559, 3: 0.403}); the beat-3 X′Y′Z′ chip now sits in beat 4, untouched. Visuals (both orientations, native 30 fps): the chromaticity diagram with Pointer's region drawing on over the measurement sentences — no gamut triangle while the region is the subject (standing locus rule) — then the three triangles grade in, one per grade sentence, each coverage figure fading in beside its name; the CIE 1931 xy diagram is named in the side text and the footer. Segments [54.21, 22.21, 33.85, 55.51, 22.04], plain 187.82 s; finals 204.87 s both orientations (3:25), 7 subtitle streams each; cue counts en 52 · fr 44 · es 43 · it 43 · pa 43 · pt 42 · zh 41; all 7 Studio SRTs regenerated (+10 s shift, first cue 10.000 s, Pointer opening in every language). Chapters recomputed: 0:00 Intro / 0:10 Pointer's gamut / 1:04 DCI-P3 / 1:26 Display P3 / 2:00 Same triangle, different white / 2:55 The wide-gamut yardstick. Built on the VM (clean_all --out + build_all, SUMMARY OK) under the owner's overnight VM-render permission (Dec 6, 2026 — a one-night override of the Mac-build split, not a change to it); frames verified in both finals (region draw-on triangle-free; settled grades; portrait persistent header + caption box clear of the text block). The current staging https://youtu.be/JSzSIY6jJZk predates this rework — STAGING TO BE REPLACED from the VM finals after the owner's review. Publish still pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — Pointer cut RE-STAGED UNLISTED (staging swap)
The Pointer intro cut was RE-STAGED UNLISTED Dec 6, 2026 as https://youtu.be/PXLqfjohHMM from the VM landscape final (204.87 s / 3:25) after the owner's review — full package verified at staging: title "What is DCI-P3?", description verbatim with the recomputed chapters (0:00 Intro / 0:10 Pointer's gamut / 1:04 DCI-P3 / 1:26 Display P3 / 2:00 Same triangle, different white / 2:55 The wide-gamut yardstick) and Previous → Ep13 (https://youtu.be/4804e7HVsd8), custom thumbnail, 15 tags, category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published. The previous staging https://youtu.be/JSzSIY6jJZk (the Dec 5, 2026 beat-4 rework cut, 150.67 s) was DELETED Dec 6, 2026 (verified gone). Publish pending the owner's go; feed launch stays Wed Jan 20, 2027.
⚠ LABEL FLAG (recorded in the publishing checklist, Ep14 instance): the staging agent reported the new staging's Studio Languages rows as "French (France)" and "Spanish (United States)" — variant labels, against the owner's one-label-per-language rule and against the plain French / Spanish presentation verified on Ep13's published tracks and on this episode's own Dec 5, 2026 staging. NOT fixed at records time — the fix (delete those two tracks, re-upload the same SRTs under plain French / Spanish) needs the owner's signed-in browser session and should land before the publish.

## Dec 6, 2026 — beat-1 lead-in fix (P3 introduced before the question)
Owner, reviewing the Pointer cut: beat 1 opened by asking "Why is P three's triangle exactly that size?" before the episode had introduced P3 at all. Decision: Pointer STAYS as beat 1, but the beat gains a lead-in that introduces the subject before the question. New opening (verbatim, as recorded): "This episode is about P three — the wide triangle movies are packaged in. But why is that triangle exactly that size? It was not picked at random. In nineteen eighty, Michael Pointer measured…" — the old opening question is replaced by the two-sentence lead + question; every later sentence of the beat is unchanged, in English and in all six translations (make_subtitles.py beat-1 lists now 10 sentences per language, 1:1 aligned).

Production: beat 1 re-recorded with Rueful Umbrella via the direct TTS route (umbrella_record.py's archive assertion blocks; text taken programmatically from panels.NARR[0]). Raw take 49.64 s → 56.92 s; pre-fix take kept as audio-umbrella/beat1-pre-leadin.bak.mp3, pre-fix clips as beat1-pre-leadin.bak.mp4 / beat1-portrait-pre-leadin.bak.mp4. Visuals re-rendered in both orientations (30 fps): the P3 triangle draws in on the chromaticity diagram as it is named in the lead-in (starting ~30% into sentence 1, where "P three" lands), holds through the question, then un-draws across the back of "It was not picked at random" — so the Pointer measurement sequence proceeds exactly as built, triangle-free while the region is the subject, grades after (window indices shifted +1 throughout beat 1: region 4–5, grades 7–9 in sentence terms). Segments [62.13, 22.21, 33.85, 55.51, 22.04], plain 195.75 s; finals 212.80 s both orientations (3:33), 7 subtitle streams each; cue counts en 54 · fr 45 · es 45 · it 44 · pa 44 · pt 43 · zh 42; all 7 Studio SRTs regenerated (+10 s shift, first cue 10.000 s, the lead-in in every language). Chapters recomputed: 0:00 Intro / 0:10 Pointer's gamut / 1:12 DCI-P3 / 1:34 Display P3 / 2:08 Same triangle, different white / 3:03 The wide-gamut yardstick. Built on the VM (clean_all + build_all, SUMMARY OK). Frames verified in both finals (verify-leadin/): landscape at 18 s — P3 triangle fully drawn on the diagram during the question; portrait at 35 s — Pointer's region mid-draw with the triangle cleared, persistent "Pointer's gamut" header and the caption box clear. The current staging https://youtu.be/PXLqfjohHMM carries the PRE-FIX beat 1 — STAGING TO BE REPLACED from these finals after the owner's review. Publish still pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — lead-in cut RE-STAGED UNLISTED (staging swap)
The beat-1 lead-in cut was RE-STAGED UNLISTED Dec 6, 2026 as https://youtu.be/t4RiFCdg_Qo from the VM landscape final (212.80 s / 3:33) after the owner's review — full package verified at staging: title "What is DCI-P3?", description verbatim with the lead-in chapters (0:00 Intro / 0:10 Pointer's gamut / 1:12 DCI-P3 / 1:34 Display P3 / 2:08 Same triangle, different white / 3:03 The wide-gamut yardstick) and Previous → Ep13 (https://youtu.be/4804e7HVsd8), custom thumbnail, 15 tags, category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published and verified in the CC menu with PLAIN French and PLAIN Spanish from the start — the LABEL FLAG recorded against the previous staging is resolved on this one. The previous staging https://youtu.be/PXLqfjohHMM (Pointer cut, pre-fix beat 1) was DELETED Dec 6, 2026 (verified gone). Playlist note: during the swap the new video was briefly added to the series playlist and removed again immediately — the playlist stands verified at exactly 13 videos, Ep1 → Ep13; Ep14 joins at the publish as usual. Publish pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — opening restructure: DCI-P3 opens, Pointer chains in second (lead-in fix rejected)
Owner, reviewing the lead-in cut on YouTube: "Nice try but this was a mistake. We should have simply used beat 3 as beat 1 and then chain into pointer gamut" — i.e. the DCI-P3 beat opens the episode and Pointer's gamut follows it. The same-day beat-1 lead-in fix is REVERTED in full and the beats are reordered. New order: 1 "DCI-P3" (22.21 s) · 2 "Pointer's gamut" (54.21 s) · 3 "Display P3" (33.85 s) · 4 "Same triangle, different white" (55.51 s) · 5 "The wide-gamut yardstick" (22.04 s).

Production: takes, clips and portrait clips swapped between beats 1–2; the Pointer beat is its PRE-LEAD-IN version — production take audio-umbrella/beat2.mp3 (= beat1-pre-leadin.bak.mp3, 49.64 s raw), clips = the pre-lead-in renders at the beat-2 position. The lead-in sentences are REMOVED everywhere: panels.py NARR/DISPLAY (Pointer beat opens on the original "Why is P three's triangle exactly that size?"), script.md, and make_subtitles.py in all 7 languages (sentence counts back to [3, 9, 4, 9, 3] per language; the six translated opening questions were re-drafted in each list's established style — no verbatim pre-lead-in translation survived — while every other sentence was verified verbatim against the pre-restructure files, and the swapped beats 3–5 are byte-identical in content). The rejected lead-in take/renders are kept in-folder: audio-umbrella/beat1-leadin-rejected.bak.mp3, beat1-leadin.bak.mp4, beat1-portrait-leadin.bak.mp4 (frame caches parked as frames_anim/beat1-leadin-rejected.bak). build_umbrella.py: HEADERS reordered, TAIL_PAD rekeyed so each pad follows its take ({1: 0.559, 2: 0.25, 3: 0.403}). make_clips.py / make_portrait_clips.py: the b1/b2 functions swapped; the Pointer function (now b2) lost its lead-in triangle block and its sentence windows were re-indexed (WIN[2]; region over sentences 3–4, grades over 6–8). VM clean rebuild SUMMARY OK: segments [22.21, 54.21, 33.85, 55.51, 22.04], plain 187.82 s; finals 204.87 s both orientations (3:25), 7 subtitle streams each; cue counts en 52 · fr 44 · es 43 · it 43 · pa 43 · pt 42 · zh 41 (the Pointer-build set); all 7 Studio SRTs regenerated (+10 s shift, first cue 10.000 s — the DCI-P3 opening in every language). Chapters recomputed: 0:00 Intro / 0:10 DCI-P3 / 0:32 Pointer's gamut / 1:26 Display P3 / 2:00 Same triangle, different white / 2:55 The wide-gamut yardstick. Frames verified in both finals (verify-restructure/): at 16 s the DCI-P3 cinema page (triangles drawing on, "Introduced 2005 · DCI"); at 52 s the Pointer beat mid region-draw, triangle-free, with the text block settled; portrait headers read "DCI-P3" then "Pointer's gamut" and the burned captions match the new order. The Facebook caption in the checklist was adjusted to match (DCI-P3 paragraph opens; the Pointer passage follows the yardstick paragraph as "And it stands on a measurement: …"). The current staging https://youtu.be/t4RiFCdg_Qo carries the REJECTED lead-in cut — STAGING TO BE REPLACED from these finals after the owner's review. Publish still pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — restructure cut RE-STAGED UNLISTED (staging swap)
The opening-restructure cut was RE-STAGED UNLISTED Dec 6, 2026 as https://youtu.be/NCgl6nuAHgQ from the VM landscape final (204.87 s / 3:25) after the owner's review — full package verified at staging: title "What is DCI-P3?", description verbatim with the restructure chapters (0:00 Intro / 0:10 DCI-P3 / 0:32 Pointer's gamut / 1:26 Display P3 / 2:00 Same triangle, different white / 2:55 The wide-gamut yardstick) and Previous → Ep13 (https://youtu.be/4804e7HVsd8), custom thumbnail, 15 tags, category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published and verified in the CC menu with PLAIN French and PLAIN Spanish from the start. The video was NOT added to the series playlist — it joins at the publish as usual (playlist stands at exactly 13 videos, Ep1 → Ep13). The previous staging https://youtu.be/t4RiFCdg_Qo (the rejected lead-in cut, 212.80 s) was DELETED Dec 6, 2026 (verified gone). Publish pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — beat 5 cut: "The wide-gamut yardstick" removed (episode now 4 beats)
Owner, reviewing the restructure staging: "I think we can take out the last beat — feels like repetition." Beat 5, "The wide-gamut yardstick" (22.04 s), is REMOVED: with Pointer's gamut (beat 2) now grading P3 against sRGB / Rec. 2020 inside the episode, the closing beat recapped ground already covered. The episode is now 4 beats — 1 "DCI-P3" (22.21 s) · 2 "Pointer's gamut" (54.21 s) · 3 "Display P3" (33.85 s) · 4 "Same triangle, different white" (55.51 s) — and ends on beat 4's closing line: "It is the same P three, and it is not the same picture." (DISPLAY: "It is the same P3, and it is not the same picture.") — a clean closer: it lands as the episode's thesis (same primaries, different white/transfer = a different picture), so the episode now ends on its sharpest line instead of a recap.

Production: beat 5 removed from panels.py (TITLES/NARR), script.md, make_subtitles.py (all 7 languages; sentence counts now [3, 9, 4, 9] per language), build_umbrella.py (NBEATS 5 → 4, BEAT_CLIP drops beat 5, HEADERS drops the yardstick; TAIL_PAD unchanged — beat 5 carried no pad, and beat 4 keeps its unpadded tail). The cut beat is preserved in-folder, nothing deleted: beat5-yardstick.bak.md (script text, all 7 languages), audio-umbrella/beat5-yardstick.bak.mp3 (take), beat5-yardstick.bak.mp4 + beat5-yardstick-portrait.bak.mp4 (clips); the production-name files (audio-umbrella/beat5.mp3, clips/beat5.mp4, clips/portrait/beat5.mp4) also remain in place, unreferenced. VM clean rebuild SUMMARY OK: segments [22.21, 54.21, 33.85, 55.51], plain 165.78 s; finals 182.83 s both orientations (3:03), 7 subtitle streams each; cue counts en 46 · fr 39 · es 39 · it 39 · pa 38 · pt 38 · zh 37; all 7 Studio SRTs regenerated (+10 s shift, first cue 10.000 s). Chapters recomputed: 0:00 Intro / 0:10 DCI-P3 / 0:32 Pointer's gamut / 1:26 Display P3 / 2:00 Same triangle, different white. Frames verified in both finals (verify-beat5cut/): at 173 s beat 4's head-to-head page, the portrait burned caption carrying the closing line under the persistent "Same triangle, different white" header; at 179 s the CHAOS outro card in both orientations — the episode ends directly from beat 4 into the outro. The checklist's Facebook caption was adjusted to match (the yardstick sentences removed; the DCI-P3 opening and the Pointer "And it stands on a measurement" passage retained verbatim). The current staging https://youtu.be/NCgl6nuAHgQ carries the superseded 5-beat restructure cut — STAGING TO BE REPLACED from these finals after the owner's review. Publish still pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — beat-5 cut RE-STAGED UNLISTED (staging swap)
The 4-beat beat-5 cut was RE-STAGED UNLISTED Dec 6, 2026 as https://youtu.be/z4ZkvIZ2sOY from the VM landscape final (182.83 s / 3:03) after the owner's review — full package verified at staging: title "What is DCI-P3?", description verbatim with the beat-5-cut chapters (0:00 Intro / 0:10 DCI-P3 / 0:32 Pointer's gamut / 1:26 Display P3 / 2:00 Same triangle, different white) and Previous → Ep13 (https://youtu.be/4804e7HVsd8), custom thumbnail, 15 tags, category Science & Technology, AI disclosure Yes, end screen → series playlist, all 7 subtitle tracks published and verified in the CC menu with PLAIN French and PLAIN Spanish from the start. The video was NOT added to the series playlist — it joins at the publish as usual (playlist stands at exactly 13 videos, Ep1 → Ep13). The previous staging https://youtu.be/NCgl6nuAHgQ (the opening-restructure cut, 204.87 s) was DELETED Dec 6, 2026 (verified gone). Publish pending the owner's go; feed launch stays Wed Jan 20, 2027.

## Dec 6, 2026 — LIVE on YouTube (publish)
Ep14 "What is DCI-P3?" went PUBLIC Dec 6, 2026 on the owner's go: https://youtu.be/z4ZkvIZ2sOY — the 4-beat beat-5 cut (182.83 s / 3:03; chapters 0:00 Intro / 0:10 DCI-P3 / 0:32 Pointer's gamut / 1:26 Display P3 / 2:00 Same triangle, different white), ending on "It is the same P3, and it is not the same picture." Playlist PLWO5bX6m1JgA verified at exactly 14 videos, Ep1 → Ep14 in order (Ep14 appended at END). Ep13 chain edits done and verified live: Ep13's description (https://youtu.be/4804e7HVsd8) gained "▶ Next episode: What is DCI-P3? — https://youtu.be/z4ZkvIZ2sOY" immediately before the © footer, and Ep13's end screen was re-pointed from the series playlist to Ep14. The ⚠ LABEL FLAG is RESOLVED — all 7 subtitle tracks on the published upload carry the plain labels (plain French, plain Spanish verified live in the CC menu, alongside English, Italian, Punjabi, Portuguese (Brazil) and Chinese (Simplified); Portuguese remains a single unsplit track; no Hindi track — owner's call still open). Ep14's own end screen → series playlist (switches to Ep15 at Ep15's publish). Feed launch stays Wed Jan 20, 2027 (Facebook Reel + profile share first, LinkedIn last; the Ep13 Reel-caption "is out now" line and the Facebook TOC-post patch ride with it).


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 3 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Also fixed: title_only.py EP_LABEL “EPISODE 15” → “EPISODE 14” (wrong episode number). Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
