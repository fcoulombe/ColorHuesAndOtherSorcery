# Episode 21 — What is Optic and Lenses? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py && python3 make_portrait_clips.py && python3 build.py`
here to rebuild every output into `out/`, then `python3 make_subtitles.py`
for the subtitle tracks. (build.py encodes with libx264 `-preset veryfast`
on this VM — the shared CPU cannot finish a medium-preset build in one
session; this is the only deviation from the Episode 6 build script it
mirrors.)

## Inputs
- `source.md` — verbatim manuscript from the Google Doc's "Camera" tab
  (retrieved Nov 25, 2026). Do not edit.
- `script.md` — narration per beat, paraphrasing source.md (never verbatim),
  479 words, 7 beats. Voice: Helio (avocado_v2:MAI_03) via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03 --output audio/beatN.mp3`,
  assembled at atempo 0.92. Spaced spellings for TTS in panels.NARR
  ("C I E", "S I", "E V", "F slash N"); panels.DISPLAY carries captions.
- Beat → visual assignment:
  1. Lenses bend light → `clips/beat1.mp4` — GENERATED video
     (media.generate_video, Nov 25, 2026): "Extreme close-up of camera lens
     glass elements in darkness, light refracting and bending through the
     curved glass with subtle rainbow dispersion at the edges, slow internal
     reflections moving, cinematic, no people, no text, no readable markings".
     1280x720, 10 s, text-free, no people. Original generation file kept
     alongside as `clips/media-generation-ep9-beat1-lens-*.mp4`.
  2. Luminance → `clips/beat2.mp4` — PROGRAMMATIC (make_clips.py): rays from
     a surface patch converge through a solid angle toward an eye; labels
     build up (intensity / unit area, CIE · ISO).
  3. Candela → `clips/beat3.mp4` — PROGRAMMATIC: candle with flickering
     flame, rays spreading per solid angle, "≈ 1 cd" callout, luminance
     unit box cd/m² = nit ("to shine").
  4. Exposure → `clips/beat4.mp4` — PROGRAMMATIC: balance diagram
     time × f-number × luminance → exposure, values cycling live, exposure
     bar filling, result in lx·s from EV.
  5. F-Number → `clips/beat5.mp4` — PROGRAMMATIC: aperture iris stepping
     f/1.4 → f/16, one stop at a time; light-throughput bar drops per stop
     (100% → 0.8%); governs light gathering · depth of field · diffraction.
  6. Exposure Range → `clips/beat6.mp4` — PROGRAMMATIC: luminance span bar,
     film ≈14 stops vs digital video ≈5.5 stops; an exposure marker slides
     inside the range while the range itself stays fixed.
  7. White Balance → `clips/beat7.mp4` — PROGRAMMATIC grade shift over a
     GENERATED still (`stills/wb-scene.png`, from
     media-generation-ep9-wb-scene-*.webp): "A still life scene on a table:
     a white ceramic mug, a bowl of fruit, and a folded white cloth, lit by
     a warm household lamp, photographed straight on, no people, no text".
     The scene's color grade shifts warm cast → neutral as the balance
     corrects (the shift IS the animation), white swatch + slider track it,
     ending with a slight cool mood push.
- Portrait visuals: `clips/portrait/beatN.mp4` (make_portrait_clips.py) —
  blurred-pad full-frame composites of the landscape visuals, 720x1280.
  Portrait pattern: NO persistent panel; topic header briefly at beat
  start (build.py), then the visual fills the frame; .ass captions
  (word-share) from panels.py.
- Topic headers (build.py, ~2.9 s, inside beat durations, both
  orientations): What is Optic and Lenses? · Luminance · Candela · Exposure ·
  F-Number · Exposure Range · White Balance.
- Series assets (shared, `../../episode/`): sting/outro MP4s (-48k
  stream-copy concat), cover `../../cover-page-image.png`.
  EP_LABEL "EPISODE 9", EP_TITLE "What is Optic and Lenses?".

## Exposure Range grounding note
Beat 6 is grounded in the LINKED Wikipedia article
(https://en.wikipedia.org/wiki/Exposure_range, fetched with browser.open
Nov 25, 2026), NOT in Doc body text — the Doc's Exposure Range section is
a link only. Facts used, paraphrased: exposure range may mean the
sensitivity range of film/sensor or the luminosity range of a scene; it is
expressed in stops, equivalent to log₂ of the contrast ratio; average
digital video ≈ 45:1 ≈ 5.5 stops; film ≈ 14 stops; changing exposure does
not change the exposure range. All other beats paraphrase source.md body
text (which itself quotes the linked Luminance / Candela / Exposure /
F-number articles).

## Outputs (out/)
- `ep9-optics-lenses-episode-landscape.mp4` — 1280x720, 179.12 s (2:59)
- `ep9-optics-lenses-episode-portrait-native.mp4` — 720x1280, 179.12 s
- `-with-intro` versions — 187.66 s; `-with-intro-outro` — 193.66 s
  (both orientations). All stereo 48 kHz AAC.
- Segment durations (s): 23.80 / 26.53 / 27.87 / 24.87 / 24.20 / 25.80 / 26.03.

## Subtitles
`make_subtitles.py`: sentence-aligned 1:1 translations (fr/es/it/pt/zh/pa,
machine draft — native review recommended), word-share timing.
35 cues in EVERY language (en/fr/es/it/pt/zh/pa), first cue 00:00:00,000,
last cue ends 00:02:59,099. Files: `subtitles/ep9-optics-lenses.<lang>.srt`
+ `script.<lang>.md`. Verified: parse OK, counts identical.

## Verification (Nov 25, 2026)
- ffprobe on all 6 outputs: correct dimensions, audio channels == 2,
  sample rate 48000, video duration == audio duration (congruent totals).
- volumedetect on the landscape with-intro-outro, 3 windows (0–30 s,
  85–115 s, 160–193 s): mean −21.5 / −31.1 / −23.2 dB, max −4.1 / −10.5 /
  −4.0 dB — no silent window (the 85 s window is a quiet narration stretch,
  not silence).
- Frame grabs viewed (verify/): beat 3 candela and beat 5 aperture in both
  orientations; TWO aperture grabs ~5 s apart (f/5.6, 6.2% bar → f/16, 0.8%
  bar, iris visibly closed — the diagram itself animates); beat 7 white
  balance (still-life scene, swatch + slider + status label).

## Known issues / imperfections
- First frame-grab pass found right-edge text overflow in beats 3, 5, 7
  (nit box, light-through line, "balanced: neutral white"); fixed in
  make_clips.py and beats 3/5/7 fully rebuilt (clips, portrait clips,
  segments, joins) — re-grabbed and confirmed inside frame. Durations
  unchanged, subtitles unaffected.
- Beat 7's balance slider knob rests at the right ("neutral") end when
  balanced; the warm→neutral labels sit under the track's left/centre.
  Readable, slightly asymmetric.
- Beat 3's longest rays cross the headline's second line at some frames.
  Cosmetic only.
- pseg6.mp4 was corrupted by a runtime interruption mid-build (no moov
  atom); it was re-encoded and the portrait joins redone
  (fix_pseg6.py, kept on the VM). finish_build.py / rebuild_357.py are
  one-off recovery drivers kept on the VM only; build.py remains the
  canonical rebuild path.
- The build needed `-preset veryfast` (see top note) and was finished in
  stages across two runtime interruptions; final outputs were verified
  end-to-end after the last rebuild.

## Mac sync
Synced Nov 25, 2026 to /Users/fcoulombe/src/ColorScienceBook/episodes/ep9-optics-lenses/
(scripts, manifest, source, clips + portrait clips, audio, panels .ass,
subtitles, stills/wb-scene.png, title cards, out/ MP4s; intermediates —
frames_anim/, headers/, title_frames_*, out/seg, out/pseg, verify/,
recovery scripts — not synced). No file exceeds 50 MB.

## FIX Nov 26, 2026 — beat 4 narration was a dragged take
The Umbrella beat4.mp3 measured 92.688s vs the Helio original's 22.872s
(4.05x) — the TTS backend rendered the passage at ~37 wpm (same failure
mode as Ep14 beat 2). Re-recorded in sentence groups with the same voice
(avocado_v2:vd2_somber_umbrella); the third sentence dragged again as a
single take (43s) and was split in two. New beat4.mp3: 26.64s (1.16x vs
Helio, normal Umbrella pace), mp3 24 kHz mono, format-matched. Defective
take preserved at beat4-defective.bak.mp3 (episode root). Series-wide
duration audit same day: no other dragged takes in Episodes 1-17.
Rebuild Ep9 locally to pick this up; subtitles re-time automatically.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 19 on-screen strings (make_clips.py); clips re-rendered (landscape + portrait). Sources fixed only; plain cuts/joins rebuild via the local build_all.

- No progressive reveal (Nov 27, 2026, visual standard 12 — the Ep16
  treatment, approved series-wide by the owner): make_clips.py
  rewritten so every page is COMPLETE from frame 1; beats 2–7 are now
  full-segment-length native 30 fps renders (were 10 s / 15 fps loop
  units), so the build never loops them. The only emphasis motion
  besides genuine demonstrations is a highlight ring following the
  narration sentence by sentence (word-share windows from
  panels.NARR, the caption timing basis). make_portrait_clips.py is
  unchanged in logic (blurred-pad composites) and was re-run over the
  new landscape clips, so the portrait clips are full-length too.
  Per-beat audit (portrait shares the landscape visuals):
  * Beat 1 — no timed elements: generated lens-glass video, no
    readable content, nothing withheld. Unchanged — it remains a
    10 s clip looped with crossfades by the build (the standard
    treatment for generated footage).
  * Beat 2 — withheld → fixed: the definition lines "LUMINANCE =
    luminous intensity / unit area" + "Light in a given direction ·
    per solid angle" (were t > 3.5 s) and "Passes through · emitted ·
    reflected" + "Standardized: CIE · ISO" (were t > 6.5 s) are
    present from frame 1. Changed: the ray draw-on (rays grew from
    the patch toward the eye over 0.5–3.5 s) — the rays are now fully
    drawn from frame 1 and light pulses travel along them (light
    moving in a direction IS the concept). Ring: definition →
    definition → passes/emitted/reflected → diagram → CIE · ISO.
  * Beat 3 — withheld → fixed: the heading lines (were t > 2.5 s),
    the "One wax candle ≈ 1 cd" callout (t > 4.5 s) and the luminance
    unit box "cd/m² = nit" + the nitēre line (t > 7 s) are present
    from frame 1. Changed: the ray-fan/wedge draw-on (scaled in over
    0.5–3.5 s) — fan and wedge are full from frame 1 with pulses
    travelling outward along the rays; the flame flicker is kept.
    Ring: heading → heading → ray fan → ≈ 1 cd callout → nit box.
  * Beat 4 — nothing was withheld: title, factor boxes, bar and
    result line were always present and the values cycle live.
    Classified a genuine demonstration, behaviour unchanged (values
    step on the original 8 s cycle; bar and result follow). Added:
    the highlight ring — sentence 1 → title; sentence 2 walks TIME →
    f-NUMBER → LUMINANCE in the narration's own phrase order;
    sentence 3 → the result line.
  * Beat 5 — withheld → fixed: "Light gathering · depth of field ·
    diffraction" (was t > 7.5 s) is present from frame 1. Kept as
    demonstration: the iris steps f/1.4 → f/16 one stop at a time
    with the throughput bar/% following — re-paced across the
    definition sentences (5%–70% of the beat, then holds at f/16)
    instead of the old loop's ~1.15 s steps. Ring: formula →
    throughput group → formula → f/ readout → three-things line.
  * Beat 6 — withheld → fixed: the digital-video bar + label (were
    t > 3 s) and the closing line (was t > 6 s) are present from
    frame 1. Kept as demonstration: the exposure marker slides
    inside the fixed film range — now for the whole clip instead of
    only after 6 s. Ring: title → both bars → title → digital-video
    bar → film bar → closing line.
  * Beat 7 — withheld → fixed: the "Goal: natural skin — / or a
    mood / style" lines (were t > 7 s) are present from frame 1.
    Kept as demonstration: the warm → neutral grade shift (the shift
    IS the animation), re-timed to the narration — warm through the
    light sentences (1–3), correcting across the white-balance
    sentence (4), neutral for the natural-skin sentence (5), cool
    mood push across the creative sentence (6); swatch, slider and
    status label track the grade as before. Ring: title → scene →
    scene → swatch/slider/status → goal lines.
  Narration, script and subtitles UNCHANGED; build_umbrella.py and
  its loudnorm chain untouched. Durations: a pre-pass
  build_umbrella.py run with the OLD clips first established the
  umbrella baseline — the out/ plains on disk before this pass were
  the retired Helio build (179.12 s), and the Nov 26 umbrella build
  had been interrupted (seg4 still held the dragged beat-4 take at
  100.77 s, seg5 was a 48-byte stub); the pre-pass run repaired both
  and measured 199.508354 s landscape / 199.508688 s portrait.
  Post-pass plains: 199.508354 s landscape (identical) / 199.509333 s
  portrait (+0.6 ms — one AAC frame of concat rounding; per-segment
  durations identical between the two builds, ≤ 0.7 ms rounding on
  two portrait segments). New clips (30 fps): 27.93 / 34.07 / 29.53 /
  28.37 / 28.97 / 27.90 s for beats 2–7, each longer than its segment,
  so nothing loops. Frame grabs from the BUILT plains (start/mid/end
  × 7 beats × 2 orientations) in verify/noreveal/: every fixed page
  is complete in its first frame and the rings land on the element
  the narration is discussing (checked visually across all beats;
  three ring boxes were widened during verification so the ring fully
  contains its text — beats 3, 5 and 7; beat 7's "As shot: warm cast"
  status ends 1 px inside its ring, verified by pixel measurement —
  tight, but no glyph is crossed). Pre-fix clips preserved at the
  episode root as beatN-pre-noreveal.bak.mp4 /
  beatN-portrait-pre-noreveal.bak.mp4 (beats 2–7); pre-pass script as
  make_clips-pre-noreveal.py.bak. Known pre-existing cosmetic
  (unchanged, out of scope): beat 3's two steepest rays cross the
  heading's second line — the old clip's settled geometry, now
  visible from frame 1. The with-intro joins in out/ still contain
  the previous plains; they regenerate on the next local build_all.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=905 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-536, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 20.1° (accent lands at ~45.8° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (20.1°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — beat-join tail fix (series audit)
Series beat-join audit (build-tools/beat-join-audit.md) found the series' only zero-air join: beat 2 → 3 had a 0.00 s tail and the next beat starts at 0.00 s — 0.00 s of air. Fix at the source: TAIL_PAD {2: 0.700} in build_umbrella.py (segment = fitted narration + pad, apad in the audio chain, loop_fc fills the visual). Verified on a VM test build: beat-2 tail 0.00 → 0.79 s, join air 0.00 → 0.79 s. Note: the beat 6 → 7 join sits exactly at the audit threshold (0.35 s in the audit, 0.34 s on re-measurement — one frame of detector jitter on unchanged takes); it was ≥ 0.35 s in the audit of record and was left unchanged per the fix rule. Subtitles probe the built segments for offsets. Owner rebuild: clean_all + build_all ep9-optics-lenses.

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py (portrait clips are the blurred-pad composite of the landscape clips, regenerated from the new landscape clips)) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. The sentence windows were KEPT — beat 7's white-balance grade choreography reads them; only the ring machinery (active(), the box tables, b4_ring_box()) was removed. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 70 frames compared (7 beats x 2 orientations; beat 1 is the generated lens clip), 10 pixel-identical. Largest diffs are portrait composites, where the ring also fed the blurred background: port beat 7 max 10.35% and port beat 4 6.83%, both visually confirmed ring-only (white ring around the photo panel / around the EXPOSURE result bar; pages otherwise identical). Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

## Nov 28, 2026 — series reorder: this episode is now Episode 13 (was 9)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 210.1°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 13" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Nov 28, 2026 — beat-join tail fix, follow-up: beat 6 → 7 padded (owner's call)
Owner decision (Nov 28, 2026): pad the borderline beat 6 → 7 join too — the last open item in the series beat-join audit. Re-measured on the built segment: beat-6 tail 0.344 s (audit printed 0.35; earlier re-measurement 0.34), beat-7 lead-in 0.00 s — join air 0.34 s. Fix at the source: TAIL_PAD in build_umbrella.py is now {2: 0.700, 6: 0.356} (pad = 0.70 − 0.344; same pattern as beat 2 — apad true silence, loop_fc fills the visual, narration untouched). Verified on a full VM build through the episode's real build path: seg6 28.383 → 28.739 s; beat-6 tail 0.34 → 0.70 s (narration still ends at 28.039 s — the pad is pure silence after it); join air 0.34 → 0.70 s. Beat 7's first subtitle cue ("Finally, not all light is the same color.") lands at 00:02:53,230 — the exact new cumulative offset (sum of seg1–seg6 durations); make_subtitles.py probes the built segments, so offsets follow automatically. No fraction-timed mid-beat titles exist in this episode (headers are beat-start overlays), so the Ep11 unpadded-duration handling does not apply here. build-tools/beat-join-audit.md updated — the audit is now closed, no open items. Owner rebuild: clean_all + build_all ep9-optics-lenses (clean mandatory — segments are cached).

## Dec 1, 2026 — room-tone bed ported from Ep7 (apad dead-air joins fixed)
Port of Ep7's room-tone join fix (owner decision Dec 1, 2026: fix the unreleased apad episodes only; Ep3 shares the defect and stays exactly as published). build_umbrella.py now mixes a room-tone bed under every segment tail -- pink noise, low-passed at 9 kHz, gained to each beat's own fitted floor level, silent until 0.25 s before the fitted take ends, fading in under the decaying tail and continuing at floor level through the whole pad -- so a padded join no longer drops into apad's exact digital zeros while the narration's own pauses sit on a noise floor. The floor is probed through the beat's own fitted chain at the centres of its first substantial pauses (per-frame RMS scan, median of up to three; head probe only as fallback -- these takes fade in over ~20 ms of digital zero and most carry a breath before the first word, and peak-based silencedetect fragments the breathy pauses). Durations, TAIL_PAD values, captions, timings, narration and visuals unchanged. Verified on full VM builds through the production chain (landscape plain; same measurement as Ep7: exact-zero share of each join gap, longest zero run, gap RMS). Owner rebuild: clean_all + build_all (clean mandatory -- segments are cached; this build skips duration-matched segments).
Before (Nov 29 local plain): padded joins beat 2 -> 3: 64.4% exact zeros, longest zero run 0.619 s, gap RMS -54.2 dBFS; beat 6 -> 7: 40.0% zeros, 0.320 s run, -57.4 dBFS. Unpadded joins were 0% zeros throughout.
After: every join 0.0% zeros, longest run 0.000 s; gap RMS -52.3 dBFS (beat 2 -> 3) and -55.1 dBFS (beat 6 -> 7), in line with the episode's own pause floor (unpadded joins -52.8...-55.1 dBFS).

Dec 1, 2026 — owner Mac rebuild verified: finals fresh 19:33 EST, 7 subtitle streams in both finals, plain duration 200.565 s (unchanged vs pre-fix baseline); landscape-final join beat 2 -> 3 measured 6.3% exact-zero share (scattered AAC samples, no dead-air stretch), longest zero run 0.024 s (was 0.619 s), gap RMS -55.3 dBFS.

## Dec 6, 2026 — Folder renamed

Folder renamed ep23-optics-lenses → ep24-optics-lenses so the folder slug matches the episode number (Ep24), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Dec 17, 2026 — Cinematic plate rework, beat 5 (test segments only)

Per the owner's cinematic-footage-first ruling (Dec 14, 2026) and his
approval of the Ep24–27 proof plates (Dec 17, 2026): the drawn
aperture iris is gone from beat 5 (F-Number). The approved proof
plate is copied into this episode's clips/ as plate-aperture.mp4
(1280×720, 24 fps, 10 s, 8,997,210 B — macro into a real lens:
coated glass, aperture blades closing to a small bright hexagon,
then opening wide to a glowing circle) and carries the beat, read
through a PlateReader (ffmpeg rawvideo pipe, PIL + numpy + stdlib
only — the Ep20/Ep21 pattern). make_clips.py changed (PlateReader +
_band + the beat-5 draw/base pair); make_portrait_clips.py changed
only in its docstring and an optional argv beat filter mirroring
make_clips.py — its composite logic is unchanged, so the portrait
beat 5 derives from the new landscape clip exactly like every other
beat (blurred-pad full-frame). All other beats are byte-identical
to before in both files (verified by diff against pre-plate
backups), and all other clips are byte-identical (md5-verified);
beat 4's exposure formulas stay diagrammatic, untouched.

Beat 5: the plate is slowed so its close → open arc plays ONCE
across the full segment (source = t × plate duration / segment
duration) instead of looping against the narration's direction —
the blades finish closing over the entrance-pupil sentence and
open wide across the closing sentences. Programmatic overlays
carry the information, timed to the narration sentences (WIN[5]
word-share windows): the readout stack (f-number, "Light through:
X% · one stop = half the light", throughput bar) fades in on the
light-gathering sentence; "f-number = focal length ÷
entrance-pupil diameter" on the ratio sentence; "Written as f/N —
dimensionless" on the f/N sentence; "Depth of field · diffraction
· exposure" on the closing sentence. The readout does NOT step on
a linear clock: it follows PLATE_APERTURE, the aperture-diameter
profile sampled from the plate frames themselves (area = diameter²
→ stops below full, snapped to the nearest stop in STOPS), so
f/16 / 0.8% lands exactly on the smallest hexagon and f/1.4 / 100%
on the full glowing circle. (A first render used a linear stop
ramp and visibly mismatched the plate — f/2.8 / 25% over the
already-full circle at 24 s; the profile mapping replaced it and
the beat was re-rendered.) The drawn iris() helper is kept unused,
as in the Ep28 precedent.

Clips re-rendered on the VM — landscape: beat5.mp4 28.37 s /
2,416,028 B (was 254,548 B); portrait: beat5.mp4 28.37 s /
1,519,788 B (was 177,852 B) — clip durations unchanged. Full-episode
test segments built with the production recipes (build_umbrella.py
+ join_umbrella.py drivers with OUT redirected) in
~/workspace/ep25-optics-lenses-testCINE/: landscape plain
200.564 s / portrait plain 200.565 s (identical to the Dec 1, 2026
Mac plain, 200.565 s), with-intro-outro 217.567 s on the VM in both
orientations — the established episode total is 217.60 s (the Mac
final's measurement; the ~0.03 s VM/Mac delta is the documented
cross-version AAC rounding in join_umbrella.py, and no duration,
timing or narration changed). Frame-verified from the re-rendered
clips and from the built test plains, both orientations (grabs in
verify-cine-plate/): plate start (wide glass, no overlays), closing
(f/2, blades' bright octagon), fully closed (f/16 / 0.8% on the
smallest hexagon, formula legible), opening (f/4 under the f/N
line), wide open (f/1.4 / 100% on the glowing circle, closing line
present); portrait band carries the same content with the
persistent F-Number header and the burned captions clear of the
overlays; no drawn-iris remnants anywhere in the plate span, and
the beat-4 exposure diagram in the built plain is unchanged. NOT
staged or published — the Mac rebuild owns the finals; verdict
pending the owner's review of the test cut.

## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 2 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).

## Dec 19, 2026 — Renumbered: Episode 25 → Episode 24

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so Optics and Lenses is now Episode 24. Folder
renamed ep25-optics-lenses → ep24-optics-lenses (two-phase
rename); in-folder slug references updated throughout, and the
drawn corner label now reads "Episode 24 · Optic and Lenses".
Intro and outro cards regenerated at the new number's
golden-angle hue, 282.7° (was 60.2° at Episode 25). Rebuilt on
the VM the same day (owner away from his Mac; VM builds
authorized for now): landscape 217.567 s, portrait 217.566 s —
the known VM reading of the Mac-established 217.60 s total
(cross-version AAC priming rounding, inside tolerance);
7 subtitle tracks (single Portuguese, no Hindi). Earlier entries
in this manifest keep the old number/slug as written at the time.

## Dec 20, 2026 — Beat-1 splice, sections-refactor finding A1

The sections refactor moved H.273/CICP (files) to Episode 33, ahead of
this episode, so Beat 1's closing line could no longer promise "displays
and files" ahead. Old line: "So before displays and files, we need the
language of light itself, measured at the lens." New line: "So before
displays, we need the language of light itself, measured at the lens."
Single-sentence splice, Rueful Umbrella, same workflow as the Dec 19/20
CICP fixes: the new sentence was recorded with /opt/hatch/bin/tts
(avocado_v2:vd2_somber_umbrella); ASR (faster-whisper small) located the
old sentence at 18.30–23.52 s of the beat-1 take; speech-RMS gain 0.719
(−2.87 dB); 5 ms crossfades; surrounding pauses preserved. Take
24.120 s → 24.580 s. Pre-fix take kept as
audio-umbrella/beat1-pre-sections-splice.bak.mp3. ASR QC of the spliced
take transcribes the new sentence exactly as scripted and the
neighbouring sentences are intact. Text updated at source: script.md,
panels.py NARR (DISPLAY derives from it), all six translated scripts
(script.es/fr/it/pt/pa/zh.md — this episode carries a single Portuguese
track), and the translation arrays in make_subtitles.py (the source the
translated scripts are generated from). This episode has no
make_timings.py / timings.json: captions are word-share (panels.py /
make_subtitles.py) and re-time from the take at rebuild. Translated
AUDIO was not touched (CICP precedent: only the English master take is
re-voiced; translated scripts are text-only). Generated subtitles/*.srt
still carry the old wording until the coordinator's rebuild. Rebuild
(clean + build) is the coordinator's step, not done here.
