# Episode 24 — Screens Technology — manifest

Completed Nov 26, 2026 (completion pass after a previous worker died mid-build).

## Inputs
- `source.md` — verbatim text of the Google Doc "Displays" tab (Screens sections), retrieved Nov 25, 2026.
- `script.md` — narration paraphrased from source.md (never verbatim), ~470 words, 6 beats.
  Voice: Helio (avocado_v2:MAI_03), TTS in `audio/beat1–6.mp3`, assembled at atempo 0.92.
- Shared series assets from `../../episode/`: series-intro-sting(.mp4 / -portrait.mp4),
  series-outro-sting(.mp4 / -portrait.mp4) — 48 kHz versions via stream-copy concat.
- Cover art: `../../cover-page-image.png` (title cards).

## Beats and visuals (all programmatic, make_clips.py — PIL frames, 15 fps, 10 s loops)
| Beat | Topic header | Visual (the diagram itself animates) |
|---|---|---|
| 1 | Screens Technology | RGB subpixel grid with sweeping highlight + pulsing backlight/self-emissive family tree |
| 2 | LCD | Two LCD layer stacks (backlight → twisting crystals → RGB filters): picture state swings open↔closed; black state closed with ~16% leak callout, output patch dark grey |
| 3 | Mini LED | 12×6 local-dimming zone grid; a moon travels across, zones light around it, blooming halo rings; live lit-zone counter |
| 4 | QLED | Blue backlight → quantum-dot film → pure red/green rays with travelling pulses; spectrum strip draws broad blue hump → narrow pure peaks (DCI-P3) |
| 5 | OLED | OLED subpixel row (OFF = pure black) vs LCD row (OFF = grey leak), pixels switching; ABL full-screen brightness bar animating |
| 6 | MicroLED + Plasma | Flickering plasma gas cells + MicroLED sweep grid; recap strip LCD·Mini LED·QLED·OLED·MicroLED·Plasma; IPS·VA variants line |

Headers: programmatic pills (build.py), ~2.9 s at each beat start inside the beat duration,
both orientations. Portrait = titles format: episode title card at start, per-beat header,
then the visual fills the frame; burned-in captions from panels.py (word-share timing);
no persistent text panel.

## Outputs (out/)
- `ep12-screens-episode-landscape.mp4` — 1280×720, **205.09 s**
- `ep12-screens-episode-landscape-with-intro.mp4` — 213.62 s
- `ep12-screens-episode-landscape-with-intro-outro.mp4` — 219.62 s
- `ep12-screens-episode-portrait-native.mp4` — 720×1280, 205.09 s
- `ep12-screens-episode-portrait-native-with-intro.mp4` — 213.62 s
- `ep12-screens-episode-portrait-native-with-intro-outro.mp4` — 219.62 s

Segment durations (s): 29.37 / 30.20 / 29.83 / 33.37 / 38.83 / 43.47.

## Verification (final files)
- ffprobe: all 6 outputs stereo (2 ch) 48 kHz AAC; video duration == audio duration within 0.05 s on every output.
- volumedetect, 20 s windows on landscape with-intro-outro: sting window −19.8 dB mean,
  narration windows −30.7…−32.4 dB mean, outro window −21.2 dB mean; no silent windows.
- Frame grabs viewed (verify/): beats 1, 2, 3, 4, 5, 6 in landscape and portrait.
  Animation proof: two landscape grabs 5 s apart in beat 3 — the moon and its lit-zone
  cluster moved across the grid (lit-zone count 9 → 10), blooming halo visible.

## Subtitles
- `script.{fr,es,it,pt,zh,pa}.md` — sentence-aligned 1:1 with script.md, header
  "Machine draft — native review recommended before publishing.", glossary per files/i18n.
  Translations were embedded in make_subtitles.py by the previous worker.
- `subtitles/ep12-screens.{en,fr,es,it,pt,zh,pa}.srt` — sentence-level, word-share timing
  within beats, offsets from final segment durations, timed to the plain episode.
- **37 cues in every language** (7/6/5/5/7/7 per beat); last cue ends at 205.066 s,
  0.022 s before the plain episode's end (205.088 s). All SRTs parse; counts identical.

## SOURCE-QUALITY note
The source's **IPS and VA sections are bare headings with no body text** in the Doc.
Per instructions they were NOT fleshed out: beat 6 carries only the single recap line
that IPS and VA panel variants exist inside the LCD family, with no invented detail.
Everything else in the narration is supported by the source text.

## Build history / known issues
- The previous worker died mid-build (out/seg held only seg1). This pass ran build.py once;
  it was killed silently mid-portrait-segments under heavy multi-episode VM contention
  (pseg5 left as a 48-byte stub, removed). Production was finished with resume_build*.py
  scripts (same pipeline code, completed steps skipped) — all in this folder with logs.
- **Portrait layout defect found and fixed during this pass:** make_clips.py used the
  absolute-centred `Ctx.Y()` mapping for relative heights/offsets, which broke every
  portrait diagram (stretched/overlapping elements). Fixed by adding `Ctx.DY()` (relative
  delta) and converting all height/offset uses; also fixed: LCD black-state leak read
  ~57% (angle formula) → now a true closed state at ~16% leak; beat-2 leak callout ran
  off the right edge → right-anchored and shortened; beat-6 plasma/MicroLED headings and
  notes collided/clipped in both orientations → shortened (portrait uses shorter variants);
  beat-3 moon was a tall oval in portrait → pixel-space radius, now round.
  All portrait clips and landscape beats 2 and 6 were re-rendered and rebuilt; final
  grabs in verify/ confirm clean frames in both orientations.
- Minor residual imperfections (accepted): the topic-header pill overlaps each diagram's
  own top title line for its ~2.9 s on screen (series-standard pattern); in portrait
  beat 1 the "BACKLIGHT + SHUTTERS" box label just touches its box's right border;
  beat-3 halo rings are slightly elliptical in portrait (anisotropic design stretch).
- Two generated clips in clips/ (beat1gen-tv-glow, beat5gen-pixel-shimmer) are unused
  alternates from the previous worker; the episode uses only the programmatic clips.

## Mac sync
Synced Nov 26, 2026 to /Users/fcoulombe/src/ColorScienceBook/episodes/ep12-screens/
(Mac online): all 96 episode files + this manifest via files.write.
Skipped per sync policy: title_frames_*, out/seg, out/pseg, __pycache__.
frames_anim/ (1,800 PNGs, 60 MB) was synced as a single archive `frames_anim.tar.gz`
(44.6 MB) in the episode root instead of 1,800 individual writes — extract it on the
Mac to restore the frames_anim/ folder; the frames are also fully regenerable from
make_clips.py.

- Nov 26, 2026 (evening): portrait B-clips generated for all 6 beats (native 720x1280, 10 s, frame-verified) in clips/portrait/beatNb.mp4 — the build uses separate portrait clips, so the two-scene rotation needs them; landscape set was completed earlier the same day. Wiring (two-scene rotation in both stages of build_umbrella.py) is the only remaining Ep12 step, held until the owner's local build_all finishes.

- Nov 26, 2026 (late evening): two-scene B-clip rotation WIRED into build_umbrella.py (owner green light: "Ep12 could use nicer animations"). Added BEAT_CLIP_B (all 6 beats) + make_two_scene_vtrack() following Ep1's pattern: in BOTH the landscape and portrait stages, each beat's segment is built as a video track of A clip (first half) + B clip (second half, clips/beatNb.mp4 / clips/portrait/beatNb.mp4), each half extended with the existing 0.8 s crossfade loop helper; narration is muxed once over the full segment, so segment durations are unchanged. All 12 B-clips were probed before wiring (10.000 s each; 1280x720 landscape, 720x1280 portrait). Full VM verification build: plain totals identical to the pre-change umbrella build — landscape 227.629583 s, portrait 227.636667 s; per-segment durations matched the baseline exactly (32.467 / 36.600 / 32.933 / 36.700 / 42.400 / 46.508 landscape; portrait within 2 ms); video vs audio duration within 0.03 s on both plains; stereo 48 kHz; silencedetect found no silence >=1.2 s in either plain. Frame grabs of second halves confirm the B scenes on screen: landscape beat 1 (RGB subpixel grid glide), landscape beat 2 (LCD cross-section with LC molecules), portrait beat 4 (QLED nanocrystal clusters, captions burned in), portrait beat 6 (MicroLED diode grid, captions burned in) — saved as verify/*-twoscene-b.png. Production note: the monolithic verification build was killed twice by runtime restarts (once in the baseline run at pseg6, once in the wired run at seg5); it was finished with a phase resume driver replicating build_umbrella.py's exact ffmpeg invocations (landscape beats 5-6, then portrait beats in two phases), which is why out/seg and out/pseg also hold the segNa/segNb/segNv intermediates. Updated build_umbrella.py (13,927 bytes) synced to the Mac byte-verified; the B-clips were already on the Mac. The user's next local build_all.py ep12 picks the rotation up.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 10 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 479-604, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 72.6° (accent lands at ~101.5° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (72.6°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — series reorder: this episode is now Episode 16 (was 12)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 262.6°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 16" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 6, 2026 — Folder renamed

Folder renamed ep26-screens → ep27-screens so the folder slug matches the episode number (Ep27), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 1 defective string corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).


## Cinematic plate — beats 1 and 5 (Dec 14, 2026)

Following the Ep20 precedent (owner ruling: generated cinematic footage first, diagrams only for genuinely diagrammatic subjects), a generated plate, `clips/plate-oled.mp4` (1280×720, 24 fps, 10 s — a dark room, a moon on a TV, a push-in resolving into a glowing pixel grid over pure black), now carries the first halves of beats 1 and 5; each segment's second half remains its existing generated B-clip (LED-wall macro for beat 1, pixel shimmer for beat 5), so both beats now play as continuous cinematic footage. Beat 1 uses the plate's full span (source = t) with overlays on the clip's cues: "EVERY SCREEN = A GRID OF PIXELS" (0.4 s), the family split — "BACKLIGHT + SHUTTERS — LCD · Mini LED · QLED" (3.2 s), "SELF-EMISSIVE PIXELS — OLED · MicroLED" (5.8 s) — and the closing line ""LED TV" = a family name, not one technology" (8.2 s). Beat 5 uses the plate's macro half, slowed (source = 3.5 + 0.65·t), with "OLED — EVERY SUBPIXEL IS ITS OWN LIGHT" (0.4 s), "OFF = PURE BLACK · INFINITE CONTRAST · INSTANT RESPONSE" (3.2 s), "ABL — A LIMITER CAPS FULL-SCREEN BRIGHTNESS" (5.8 s), and "WOLED's white subpixel washes out saturated color — QD-OLED fixes it" (8.0 s). Overlays follow the episode's existing all-caps headline style (white/light-grey on a feathered gradient band) rather than Ep20's sentence case, to stay consistent with this episode's drawn pages. Portrait renders the plate natively in the Ep20 derivation geometry (blurred, darkened cover + plate fitted to width at y=437). The drawn versions are kept in make_clips.py as `_b1_diagram` / `_b5_diagram` (unused). Beats 2, 3, 4, 6 are untouched — subpixel layouts and the quantum-dot diagrams stay drawn, as ruled. Implementation mirrors Ep20: a `PlateReader` (ffprobe-probed fps, ffmpeg rawvideo pipe, PIL + stdlib only — no numpy in this episode) in make_clips.py; `render()` now also exposes the frame as `ctx.im` for the paste. No narration, timing, or duration changes (clips stay 10.0 s; the episode's 244.67 s total unchanged). Verified on the VM: re-rendered clips/beat1.mp4 (1,596,468 B), clips/beat5.mp4 (1,771,586 B), clips/portrait/beat1.mp4 (1,011,744 B), clips/portrait/beat5.mp4 (1,138,620 B), all 10.0 s, frame-checked in both orientations; full-episode test segments built with the production recipes to ~/workspace/ep28-screens-testCINE/ (landscape plain 227.646 s, portrait plain 227.650 s — segment sums, cards/sting excluded as in production plains) and frame-checked (beat-1 plate + overlays, beat-5 plate + overlays, beat-4 quantum-dot diagram unchanged, portrait beat 5 with header + caption). Production finals rebuild on the Mac with the standard clean+build block.

## Dec 19, 2026 — Renumbered: Episode 28 → Episode 27

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so Screens is now Episode 27. Folder renamed
ep28-screens → ep27-screens (two-phase rename); in-folder slug
references updated throughout. Intro and outro cards regenerated
at the new number's golden-angle hue, 335.2° (was 112.7° at
Episode 28). Rebuilt on the VM the same day (owner away from his
Mac; VM builds authorized for now): landscape 244.667 s,
portrait 244.666 s — the established total; 7 subtitle tracks
(single Portuguese, no Hindi). Earlier entries in this manifest
keep the old number/slug as written at the time.

## Dec 21, 2026 — Renumbered: Episode 28 → Episode 23 (04:46 EST rulings)

François moved Screens (and CRT, glued to it) BEFORE the projector family: this survey is now Episode 23, CRT Episode 24, and the Projectors survey Episode 25. Card hue is now 145.2° (was 326.9° at Episode 28). Intro and outro cards regenerated from build-tools/sections.json and verified from the rendered landscape frames (title "Screens Technology", teal-cyan accent at the new hue); card files only — no re-join, no narration change. The script was read for positional references: it contains none (beat 6's "Before all of these came plasma" is historical ordering, not episode position), so nothing is flagged. Publishing assets re-extracted as ep23-youtube-thumbnail.png and ep23-reel-cover-introcard.png. Earlier entries in this manifest keep the old number as written at the time.

## Dec 21, 2026 — Section split (04:56 EST): number unchanged, now in the Screens section

François split "Displays and Projectors" into two sections: Screens (22–30) and Projectors (31–34). This survey stays at Episode 23, now in the Screens section; card hue unchanged at 145.2°. Cards were regenerated from build-tools/sections.json and verified from the rendered landscape frame (title "Screens Technology", teal-cyan accent) — byte-identical to the 04:46 EST regeneration, as expected. Card files only — no re-join, no narration change. Publishing assets unchanged (ep23 pair). Earlier entries in this manifest keep the old numbers as written at the time.
