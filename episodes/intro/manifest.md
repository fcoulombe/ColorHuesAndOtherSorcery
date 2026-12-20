# Episode 1 — Intro — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here to rebuild every output into `out/`.

## Inputs
- `script.md` — narration per beat (the source of truth for words).
- `clips/beatN.mp4` — generated source clips (1280x720, 10 s each). Archived
  here because re-generating from a prompt will not produce identical clips.
  Prompts used (media.generate_video, Nov 25, 2026):
  - beat1: "Over-the-shoulder view of two silhouetted people sitting at a professional color grading monitor in a dark studio, the screen filled with colorful video scopes and color wheels, one person slowly turns their head toward the other, cinematic mood, faces not visible, no text"
  - beat2: "A wall of monitors in a dark room all showing the same colorful landscape image, one monitor in the center gets color corrected and looks perfect, then three other monitors suddenly shift colors and look wrong, calendar pages flipping fast in the foreground, no people, no readable text"
  - beat3: "A colorful film frame travelling along a dark industrial pipeline of machines on a conveyor, its colors gradually draining to dull grey as it passes each machine unchecked, a red warning light flashing at the end of the line, no people, no text"
  - beat4: "A sleeveless dress on a mannequin against a plain background in ambiguous mixed lighting, the dress colors subtly shifting between dark blue with black lace and pale white with gold lace as the light slowly changes, hypnotic and still, no people, no text"
  - beat5: "A white sheet of paper standing on a table in a cozy room while the room lighting slowly changes from warm orange lamplight to cool blue daylight, the paper keeps looking white the whole time, a quiet demonstration of color constancy, no people, no text" (archived, alternate for beat 5 — unused in v1)
  - beat6: "A colorful image travelling through a chain of glowing devices, a camera, a computer chip and a large cinema screen, at each step the colors lock in stable and vivid with a subtle pulse of light, ending perfectly displayed on the big screen, no people, no text"
- Beat → clip assignment: beat1→beat1.mp4, beat2→beat2.mp4, beat3→beat3.mp4,
  beat4→beat6.mp4 (chain), beat5→beat4.mp4 (dress), beat6→beat6.mp4 (chain callback).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Regenerable from
  script.md; archived because voice renders vary slightly.
- Series assets (shared, one level up in `../../episode/`): sting MP4s,
  cover `../../cover-page-image.png`, dub track.

## Build (build.py)
1. Per beat: loop the clip to the narration length, slow narration
   (atempo 0.92), replace clip audio → `out/seg/segN.mp4` (1280x720).
2. Concat → `out/intro-episode-landscape.mp4`; sting prepended →
   `out/intro-episode-landscape-with-intro.mp4`.
3. Portrait: per-beat designed frames (720x1280: header, clip card, panel,
   captions) drawn by `panels.py` into `panels/`, composited in ffmpeg →
   `out/intro-episode-portrait-native.mp4` and `-with-intro.mp4`.

## Panels (one idea per beat)
1. The quote, large: "sRGB — pretty straightforward, right?" + who/where.
2. "5 years" + fix one → break three diagram.
3. Timeline: color skipped at every stage → SHOW-STOPPER flag at the end.
4. Chain: CAMERA → FILE → GPU / API → DISPLAY, colors shifting per hop.
5. The dress in two readings: blue/black vs white/gold swatches +
   light → eye → brain.
6. The chain locked, colors stable + "Let's untangle it." + series roadmap.

## Dress clip regenerated (Nov 25, 2026)
User: the v1 dress clip showed a long lace evening gown — no stripes, not THE dress.
v2 (now clips/beat4.mp4) brief: "knee-length dress on a headless dress-form mannequin, BOLD HORIZONTAL STRIPES — wide alternating royal blue and black bands, black lace trim at neckline and waist, lighting shifting warm (reads white/gold) to cool (reads blue/black), stripes visible throughout, no people, no text." Frame-verified: unmistakably the striped dress in both light states. v1 kept as clips/beat4-v1-nostripes.mp4. Only segment 5 rebuilt; durations unchanged.

## Restructure — 7 beats (Nov 25, 2026)
User added a "Color" section to the Doc's Intro tab and chose Option A: a new
Beat 2 ("So what are colors anyway?") right after the cold open, full section.
Old beats 2-6 renumbered to 3-7 (audio files renamed to match). New assets:
clips/beat7.mp4 (apple + stylized eye in red light, then a hardware-store wall
of red paint swatches; prompt in color-section-integration-drafts.md lineage),
audio/beat2.mp3 (Helio, 36.8s raw). Episode runtime grows past 3:00 at the
user's explicit OK. Option B draft remains in color-section-integration-drafts.md.

## Beat 2 visual structure (Nov 25, 2026, per user's looping note)

Beat 2 is built from TWO scenes of clips/beat7.mp4, not one looped clip:
pre-cut assets clips/beat7-eye.mp4 (0–4.2s) and clips/beat7-swatch.mp4
(6.0s–end), and the narration split at the silence after "...same as my
green?" into audio/beat2a.mp3 + audio/beat2b.mp3 (raw split 20.4s). Each
scene is slowed 2x and looped ~2x under its half. build.py's build_beat2()
reproduces this. Pipeline rule going forward: beats over ~25s get at
least two distinct visuals; Wikipedia/Commons images are the first
source to check for stills.

## Retrofit — topic headers + on-screen text (Nov 25, 2026)

Per the owner's visual standards (after the Episode 3 feedback), this
episode was retrofitted by `overlays.py` (data + PIL rendering + ffmpeg
overlay pass, wired into build.py). NO durations changed — overlays sit
ON the existing segments and audio is stream-copied, so the finished
7-language subtitle tracks stay in sync.

Landscape: each beat opens with a topic header (~2.9s, top-left block:
"EPISODE 1 · BEAT n OF 7" + title + orange rule), then brief supporting-
text chips (bottom-left, ~4.6s each) timed to the narration by word share.
Headers: 1 "Cold open: the question" · 2 "So what are colors anyway?" ·
3 "Five years of color hell" · 4 "The paradox" · 5 "Everything reads
color differently" · 6 "The Dress: it ends in a brain" · 7 "The promise".
Support chips include: "no observer → no color", "CAMERA → FILE →
GPU / API → DISPLAY", "land one fix → break three other cases",
"same numbers, different colors" (full list in overlays.py SUPPORT).

Portrait redesign (same date, owner correction after watching the old
portrait cut): the persistent designed panel is GONE. The clip now fills
the frame — blurred/darkened fill behind a full-width centred clip —
with burned-in captions. Beat 1 opens with the episode-title banner
("Colors are complicated", 0–2.9s) followed by the beat's topic banner
(3.0–5.6s); every other beat opens with its topic banner (0–2.9s).
Support chips appear as brief overlays only. panels/beatN.png are kept
as still assets but are no longer composited into the portrait video.

## Verification of the retrofit build (Nov 26, 2026)

The rebuilt outputs were verified after the retrofit worker was lost to
an infrastructure error; the build itself had completed via build.py.

- Durations unchanged (subtitle tracks stay in sync): landscape
  178.42s, +intro 186.96s, +intro+outro 192.96s; portrait-native
  178.45s, +intro 186.99s, +intro+outro 192.99s (targets ≈178.3 /
  186.9 / 192.9).
- Frame checks: landscape headers render at beat starts — beat 1
  "Cold open: the question" over the grading-suite clip, beat 3 "Five
  years of color hell" over the monitor wall, beat 5 "Everything reads
  color differently" over the device-chain clip. Portrait: beat 1 opens
  with the episode-title banner "Colors are complicated", then the
  topic banner; beat 7 banner "The promise"; a mid-beat portrait frame
  (beat 3) confirms NO persistent panel — clip full-width over blurred
  fill, captions at the bottom only.
- Audio: all six outputs stereo, 48000 Hz; silencedetect scan
  (≥20s spans below −50 dB) found zero silent windows in every output.

## Audition — British female re-voice (Nov 26, 2026)

The user picked a British female narrator (voice 3 of the South
London / Cambridge set, avocado_v2:vd2_r8_rep5k_2840_v068_28k_g5k) to
audition on Episode 1 before deciding on a series-wide re-voice.
Built by `build_audition.py`: identical pipeline to build.py (same
clips, panels, headers, title cards) with the narration re-recorded
into `audio-british/` (beat1, beat2a, beat2b, beat3–beat7; script.md
texts verbatim) and outputs in `out-british/`. The delivered Helio
version in `out/` is untouched.

- Durations: plain 204.55s in both orientations (Helio: 178.42s —
  this voice runs ~15% slower); with-intro-outro 219.11s
  (Helio: 192.96s).
- Subtitles: the English track was regenerated against the new
  segment durations (word-share, 43 cues, `out-british/intro.en.srt`).
  The other 6 languages were NOT re-timed — that happens only if the
  voice is approved for the full series.
- Join method differs from build.py on purpose: the shared sting
  files were re-encoded (24 fps, timebase 1/12288) during the CHAOS
  rebrand, and stream-copy concat against the 30 fps episode now
  inflates the video timestamps (~+54 s phantom duration; audio
  stays correct). build_audition.py therefore joins with the concat
  FILTER + re-encode, from snapshots in `out-british/joinparts/` —
  the rebrand also rewrote the outro mid-join once, corrupting a
  read; snapshotting the four parts first prevents that.
- Verification: video vs audio duration Δ ≤ 0.014 s on all four
  outputs; stereo 48 kHz throughout; silencedetect (≥20 s spans
  below −50 dB) found zero silent windows in every output; windowed
  mean volume on the joined landscape −16.4…−30.6 dB (sting −20.5,
  narration −26.7…−30.6, outro −16.4); frame grabs confirm the
  beat-1 header in landscape and burned-in captions + support chip
  mid-beat-3 in portrait.

- Nov 26, 2026 (user feedback): beat 2 scenes replaced. beat7-eye.mp4 regenerated (same apple/puppet concept, smooth stable motion, full 10 s — the old one was a jittery 4.3 s cut). beat7-swatch.mp4 replaced per user suggestion: hands flipping a Pantone swatch book settling on the red pages, finger on one red chip — replaces the jittery hardware-store red swatch wall. Originals preserved at episode root as beat7-eye-jittery.bak.mp4 / beat7-swatch-store.bak.mp4. Same filenames, no build change; durations unchanged (clips loop to narration).

- Nov 26, 2026 — French dub pilot, ROUND 1 (voice casting). User approved a French pilot of Ep1; casting samples recorded before any full dub, mirroring how Rueful Umbrella was picked for English. The catalog's French bench is small: 15 voices, ALL French Canadian (fr_ca) — 7 male, 8 female; no European-French voices exist. Shortlist (male, closest to Rueful Umbrella's deep/older/storyteller brief): (1) Consoling Cottage — avocado_v2:vdc_2561_fr_ca — deep, warm, thoughtful/comforting, Old; (2) Cranky Accordion — avocado_v2:vdc_13210_fr_ca — deep, husky, resonant/round, Middle-aged; (3) Earnest Woodstove — avocado_v2:vdc_5723_fr_ca — mid-range, resonant, serious/thoughtful, warm rasp, Old. Sample passage: dub-fr/sample-passage.txt (94 words — script.fr.md beat 1 in full + beat 2's first two sentences; spoken-form adaptation: "S R G B" spaced so the French voice uses French letter names, em dash before "la lumière" replaced by a colon). Samples in dub-fr/samples/sample-{1,2,3}-*.mp3 (31.1 s / 26.7 s / 28.4 s; ~181 / ~211 / ~199 wpm — all brisker than the English narrator, sample 1 the most measured). QC: exact voice IDs confirmed in TTS output (no substitution), no silences >1.0 s, no dragged or false-start takes; faster-whisper (small, fr) transcription of all three matches the passage — key terms intact (pétrin, cicatrices de guerre des couleurs, observateur, système visuel); sample 3's final word ("colorée") transcribed slightly garbled, samples 1–2 clean. NOT synced to the Mac (samples are for in-chat audition). Full-episode French dub awaits the user's voice pick.

## French dub pilot — round 2 (Nov 26, 2026)
Voice: Cranky Accordion (avocado_v2:vdc_13210_fr_ca), user-picked in round 1.
Full Ep1 French dub recorded from script.fr.md, adapted to spoken form in
dub-fr/spoken-script.fr.md (acronyms as spaced French letter names, beat 2
split 2a/2b at the English boundary). Raw takes in dub-fr/raw/, tempo-fitted
takes in dub-fr/fitted/ (per-beat atempo = FR raw / EN raw so each fitted
file matches its English audio-umbrella duration; the build's own atempo
0.92 then lands every French segment exactly on the English segment length).

| beat | EN (s) | FR raw (s) | atempo | fitted (s) |
|------|--------|-----------|--------|------------|
| 1 | 18.768 | 14.880 | 0.793 | 18.748 |
| 2a | 22.200 | 23.112 | 1.041 | 22.211 |
| 2b | 16.992 | 19.920 | 1.172 | 16.995 |
| 3 | 30.648 | 26.088 | 0.851 | 30.629 |
| 4 | 23.880 | 22.800 | 0.955 | 23.867 |
| 5 | 21.672 | 23.688 | 1.093 | 21.686 |
| 6 | 23.712 | 28.848 | 1.217 | 23.721 |
| 7 | 16.008 | 14.328 | 0.895 | 15.997 |

QC: no dragged takes (max ratio 1.22x), no silences >1.2 s, ASR
(faster-whisper small, fr, p=1.00 on all) sentence-exact on all 8 raw
beats — no false starts/repeats; spot ASR on fitted beats 1 and 6
confirms the words survive the tempo fit. FLAG for the user's ear:
beat 1 is fitted at 0.793x (just past the 0.80 slow-down threshold —
this voice reads beat 1 briskly, so it is stretched ~26% to fill the
English window); beat 6 at 1.217x is the largest speed-up.

Pilot files (in out/): ep1-intro-episode-landscape-with-intro-outro-dubfr.mp4
and ep1-intro-episode-portrait-native-with-intro-outro-dubfr.mp4 = canonical
English with-intro-outro + the French joined cut's audio as a second track
(AAC stereo 48 kHz, language fra, title "Français"; English default).
Method note: the French plains were produced by swapping the fitted French
narration (at the build's atempo 0.92) into copies of the canonical build's
overlay segments — the build's video path is narration-independent and the
fitted durations equal the English ones, so the French plains match the
English plains to the millisecond (189.121 s landscape / 189.088 s portrait);
a full build_umbrella run in a copy was started but superseded by this
route on the 1.5-CPU VM (its per-frame overlay stage runs ~3.5 min/segment).
French joined cuts were then made with the stock join_umbrella.py (same
intro card + outro, 7 subtitle tracks embedded). Verified: 1 video + 2
audio + 7 mov_text streams, durations within 14 ms of the English files,
FR-track energy healthy in every 10 s window (no silent windows).
Known pilot limitation: portrait burned-in captions remain the English
ones (panels/*.ass), same as a stock build would produce; French viewers
have the embedded French subtitle track.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 21 on-screen strings (overlays.py support chips + panels.py). Sources fixed only; plain cuts/joins rebuild via the local build_all.

Loudness amendment (user, Nov 26, 2026 — "some voices are going up and
down in loudness; make sure they're all the same loudness"): the fitted
French narration was loudnormed per beat to -16 LUFS integrated /
TP -1.5 dBTP (two-pass loudnorm, linear). Pre-norm the beats measured
-24.2 to -27.3 LUFS (a 3.1 LU spread — the wandering the user heard);
post-norm they measure -16.40 to -16.97 LUFS, TP -1.35 to -1.60 dBTP,
durations unchanged to the millisecond. Pre-norm fitted files preserved
in dub-fr/fitted-prenorm/. The pilot files above were rebuilt from the
normalized narration: the FR track of the final landscape pilot measures
-16.16 LUFS integrated (whole track incl. sting music), and narration
windows now sit at -18.9 to -20.4 dB mean volume (was -26.6 to -29.9).
Note: the pilot's EN track is the current canonical English at
-23.15 LUFS — it predates the series-wide build normalization to
-16 LUFS; once that lands and Ep1 is rebuilt/re-muxed, EN and FR will
sit at the same level.

## French dub pilot — round 3 (Nov 27, 2026)
Voice: Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k).
The owner rejected Cranky Accordion's fr-CA accent after hearing the
round-2 pilot, chose the neutral/European direction, then women's
voices, and picked Savvy Trinket from the round-3 samples (full casting
record in dub-fr/casting-fr.md). Same spoken script, same texts
(dub-fr/texts/), same fitting approach; only the voice changed. Cranky
artefacts preserved in dub-fr/raw-crankyaccordion-bak/,
dub-fr/fitted-crankyaccordion-bak/ (incl. prenorm/),
dub-fr/ep1-intro-french-audio-track-crankyaccordion.m4a and
out/*-dubfr-crankyaccordion.mp4.

| beat | EN (s) | FR raw (s) | atempo | fitted (s) |
|------|--------|-----------|--------|------------|
| 1 | 18.768 | 19.560 | 1.042 | 18.776 |
| 2a | 22.200 | 23.952 | 1.079 | 22.208 |
| 2b | 16.992 | 18.048 | 1.062 | 16.999 |
| 3 | 30.648 | 34.632 | 1.130 | 30.656 |
| 4 | 23.880 | 24.912 | 1.043 | 23.891 |
| 5 | 21.672 | 21.192 | 0.978 | 21.664 |
| 6 | 23.712 | 26.928 | 1.136 | 23.716 |
| 7 | 16.008 | 16.440 | 1.027 | 16.019 |

QC: exact voice IDs on all 8 takes; duration ratios 0.93–1.10 vs the
voice's sample pace (no dragged takes); no silences >1.2 s; ASR
(faster-whisper small, fr, p=1.00 on all) sentence-exact on all 8 raw
beats — no false starts/repeats. Fitted files loudnormed per beat to
−16 LUFS class (−16.44…−17.11 measured; beat 3 TP-tamed at a −2.0
target, −17.00/−2.07); pre-norm fits in dub-fr/fitted-prenorm/.
HEADLINE for the user's ear: every fit factor is inside 0.978–1.136 —
round 2's flagged extremes are gone (beat 1 was 0.793x, now 1.042x;
beat 6 was 1.217x, now 1.136x). He judges voice + tempo together.

Pilot rebuild method: the round-2 segment swap needed the canonical
build's segment files, which no longer exist on the VM, so the pipeline
ran end-to-end instead — a full stock build_umbrella + join_umbrella
in a scratch copy of the episode with the fitted French files as its
audio-umbrella (scratch folder deleted after). French plains 189.188 s
landscape / 189.176 s portrait (English 189.121 / 189.088). Pilots =
current canonical English with-intro-outro (now the −16 LUFS
normalized build, so EN and FR sit at the same level, closing the
round-2 note above) + the French joined cut's audio as second track
(AAC stereo 48 kHz, language fra, title "Français"; English default):
out/ep1-intro-episode-landscape-with-intro-outro-dubfr.mp4 (206.140 s)
and out/ep1-intro-episode-portrait-native-with-intro-outro-dubfr.mp4
(206.116 s) — within 16 ms of the canonical finals. Studio track
re-exported: dub-fr/ep1-intro-french-audio-track.m4a (AAC 128k,
language fra, 206.141 s). Verified: 1 video + 2 audio + 7 mov_text per
pilot; FR track −15.88 LUFS integrated incl. sting; narration windows
−18.1…−19.5 dB mean volume in every 10 s window; spot ASR on the
joined cut confirms beats 1 and 6 in their windows. Known pilot
limitation unchanged: portrait burned-in captions remain the English
ones; French viewers have the embedded French subtitle track. NOT
uploaded anywhere — awaiting the owner's verdict on the new voice.

- Caption system pilot (Nov 27, 2026 — owner, on the portrait final:
  the baked-in subtitles "do a really bad job at keeping sentences
  complete" and the font is "real hard to read"). Root causes:
  panels.write_ass chunked the narration by a raw 64-char word-share
  split (cues like "own way. And the standards keep evolving. If you
  don't define"), and the .ass style was DejaVu Sans Bold 34 with no
  backing box. Fixes, all at source:
  * Sentence-aware cue splitting, shared by both caption forms:
    panels.py now owns split_sentences() + cue_chunks(); a cue never
    crosses a sentence boundary, and a sentence over the cue cap
    (84 chars / 2 PIL-measured lines; 36 chars for zh) breaks only at
    clause boundaries (comma / semicolon / colon / em dash;
    conjunction as fallback). make_subtitles.py imports the same
    chunker, so SRT cues and burned .ass cues are textually identical
    (EN). Verified structurally: every sentence in all 7 languages is
    exactly tiled by its cues; no cue over cap. Cue counts now differ
    per language by design (en 64, fr 61, es 58, it 60, pt 58, zh 48,
    pa 58 — was 45 sentence cues each). Beat 5 example — old cue
    "own way. And the standards keep evolving. If you don't define"
    is now the two sentence cues "APIs, libraries, and hardware each
    read it their own way." / "And the standards keep evolving.", and
    the long closing sentence splits at its commas.
  * Readable style: Inter SemiBold 40 (was DejaVu Bold 34), white on
    a semi-transparent black ROUNDED box drawn as an ASS layer-0
    drawing under each cue, sized from PIL measurements of the cue's
    own lines (cue text carries explicit \N breaks; WrapStyle 2).
    The font is BUNDLED at build-tools/fonts/Inter-SemiBold.ttf
    (Inter 4.0, SIL OFL 1.1; LICENSE-Inter.txt beside it) and
    build_umbrella.py passes it to libass via the subtitles filter's
    fontsdir, so VM and Mac render identical captions.
  * Durations unchanged: timing is still word-share over the same
    segment durations; EN SRT span is exactly 189.0 s; no finals
    were rebuilt for this pilot. Old .ass/.srt kept as .bak beside
    the new files; panels.py / make_subtitles.py / build_umbrella.py
    also kept as .bak.
  * Frame verification: episodes/ep1-intro/verify-captions/ (beat 5
    full-sentence cue, beat 5 clause-split cue, beat 2 clause cue
    with the box visible over a bright background, beat 1 sentence
    cue), rendered through the production portrait chain.
  * Mac build note: panels/beat*.ass and panels/*.png regenerate
    automatically during build_umbrella (write_ass / panels import);
    subtitles/intro.*.srt regenerate in make_subtitles. The burned
    captions live in out/pseg/, so clear out/seg/*.mp4 and
    out/pseg/*.mp4 before the build to be certain no cached segment
    survives. subtitles/intro.en.studio.srt (EN SRT + 10 s intro
    card, for YouTube) is NOT regenerated by any build step — it was
    regenerated on the VM and synced.
  * SERIES ROLLOUT SCOPE (per episode, on owner approval after he
    sees Ep1 built): (1) panels.py — port the caption block
    (FONT_DIR/CAP_* constants, cap_lines, split_sentences,
    _clause_pieces, _split_long, cue_chunks, _rrect_path, new HDR
    styles, write_ass); episodes whose panels.py has different
    PlayRes/margins need CAP_MAXW/MarginV checked against their
    geometry. (2) make_subtitles.py — drop its local splitter, import
    panels.split_sentences, chunk via panels.cue_chunks in write_srt,
    drop the identical-cue-count assert. (3) build_umbrella.py — add
    fontsdir to the portrait subtitles filter call. The font itself
    is project-level (build-tools/fonts/) — already shared, no
    per-episode copy. Then regenerate .ass + SRTs (automatic in a
    build) and clear out/seg + out/pseg caches per episode.

## 2026-11-27 — Beat 3 scene A: flipping-calendar clip replaced

  * Owner verdict on the built episode: the beat-3 scene-A sequence
    "is nice but the flipping calendar makes no sense" (visual
    standard #1 — the visual must depict the actual concept).
  * Old scene: clips/beat2.mp4 (was BEAT_CLIP[3]) — a monitor wall
    showing one landscape image in many color grades, with a spiral
    desk calendar in the foreground whose pages flip through the
    shot (mid-flip at ~8 s). Nothing in the narration is about
    calendars or dates; the calendar was a literal "fast forward
    five years" gimmick dominating the foreground.
  * Narration the scene serves (plain cut 63.00–79.66 s, beat 3
    first half): "Fast forward five years, and I am still trying to
    figure out s R G B, and everything else that spins around color
    science. Because colors are fundamental to computer graphics.
    You decode color from every image that comes in, and you encode
    it again on the way to the display." (The last sentence ends
    2.4 s into scene B.)
  * New scene: clips/beat2-wall.mp4 (raw generation kept alongside
    as clips/beat2-wall-raw.mp4) — the same monitor wall filling
    the whole frame: the same mountain-lake image on every screen,
    each rendered in a different color grade (green-shifted,
    washed out, orange, dark/clipped, purple, blue), slow sideways
    camera drift. No calendar, no people, no text. It depicts the
    narration's decode -> encode claim directly: one image comes
    in, a different color rendition comes out of every display.
  * Wiring: build_umbrella.py gained a scene-A filename override,
    BEAT_CLIP_FILE = {3: "beat2-wall"}, used where the segment
    builder resolves the beat's clip path. clips/beat2.mp4 stays
    on disk, unused. Scene B (clips/beat3b.mp4 — broadcast scopes)
    and the 0.8 s crossfade loop wiring are unchanged.
  * Format identical to the replaced clip: 1280x720, h264
    yuv420p, 24 fps, 10.000 s, AAC mono 24 kHz (clip audio is
    discarded by the build, as before).
  * Verification (hybrid, no full-episode encode): beat 3's
    landscape segment test-rendered with the production
    build_two_scene + landscape overlay pass — segment duration
    33.31 s, unchanged. Grabs in verify-calendar/: scene A at 6 s
    and 14 s (wall drifting, grades distinct, no calendar),
    scene B at 25 s (scopes, unchanged).
  * Mac rebuild: clear episodes/ep1-intro/out/seg/*.mp4 and
    episodes/ep1-intro/out/pseg/*.mp4, then build_all.py ep1-intro.

## Pantone swatch-book stutter fix (Nov 27, 2026)

- Owner report: beat 2's second scene (the Pantone swatch book flipping,
  clips/beat7-swatch.mp4) stutters in the built episode; everything else
  is fine.
- DIAGNOSIS: the source clip is clean — native 24 fps CFR, 240 frames,
  10.0 s, 1280x720, zero duplicated frames (frame-difference analysis:
  0/239 consecutive pairs near-identical). The stutter is manufactured
  by the build: build_beat2 slows the scene 2x with a bare
  setpts=2.0*PTS (frame-hold slowdown, no interpolation), dropping the
  motion to 12 unique fps, then fps=30 conforms 12->30 by holding each
  frame an uneven 2/3/2/3 times. Measured on the built seg2b: 332/553
  consecutive frame pairs (60.0%) were near-exact duplicates; median
  inter-frame difference 0.05 (frozen picture 60% of the time).
- FIX AT THE SOURCE (clip file, build script untouched): the clip was
  motion-interpolated 24 -> 60 fps with ffmpeg minterpolate
  (mi_mode=mci, mc_mode=aobmc, me_mode=bidir, vsbmc=1; libx264 crf 17,
  preset slow, yuv420p, audio copied). Interpolating to 60 (not 30) is
  deliberate: the build's own 2x setpts slowdown then lands on exactly
  30 unique fps and its fps=30 step becomes a 1:1 pass-through. New
  clip: 60 fps constant, 596 frames, 10.000 s, 1280x720 — duration and
  resolution identical to the original, so loop_fc timing (L = 20 s >=
  the 18.47 s scene) and every other build input are unchanged. The
  portrait chain inherits the fix (pseg2 derives from seg2). Original
  kept as clips/beat7-swatch-pre-interp.bak.mp4.
- VERIFICATION (no full-episode encode): the production build_beat2 was
  run end-to-end for beat 2 only. New out/seg/seg2b.mp4: 554 frames,
  30 fps, 18.467 s (same as before); near-duplicate consecutive pairs
  fell from 332/553 (60.0%) to 12/553 (2.2%) at MAD<0.25 — the residual
  pairs are genuinely still moments (hand resting on the red spread).
  Median inter-frame difference 0.05 -> 3.11. Frame grabs in
  verify-pantone/: flip-f1/f3/f6 (consecutive frames mid-flip — smooth
  progressive page curl, static page text stays crisp), seg2r-midflip
  (page mid-turn through the full overlay chain), seg2r-chip-window
  (the "Pantone gives every shade a name and a number" chip over the
  red spread, finger settled on a red chip — scene and overlay sit
  correctly).
- Mac build note: clear the ep1 segment caches so seg2/pseg2 rebuild
  from the new clip: rm -f episodes/ep1-intro/out/seg/*.mp4
  episodes/ep1-intro/out/pseg/*.mp4, then build_all.py ep1-intro.

## Intro card TITLE-FIRST redesign — PILOT (Nov 28, 2026)
- Owner: the episode title wasn't emphasized enough; it now sits
  ABOVE the show title as the first/strongest read on the card.
- Sources changed at build-tools level (no per-episode hacks):
  build_sting_portrait.py (art 496->400 at (160,24); acrostic 47->38 px
  from y=624, pitch 44; rule 858; credit 24 px at 870),
  build_sting_landscape.py (acrostic 54->42 px from y=308, pitch 50;
  rule 572; credit 28 px at 586), make_intro_cards.py (new fit_wrap()
  two-line sizing, title cap 60 px; portrait title zone bar y=452,
  title from y=468; landscape bar 84, label 102, title from 140).
- Regenerated: all four episode/series-intro-sting*.mp4 (original
  audio stream-copied per file) and THIS episode's intro-card.mp4 /
  intro-card-portrait.mp4 only. Pre-change files backed up under
  build-tools/pre-titlefirst-backup/.
- Verified on the settled 7 s frames (verify-introcard-v2/):
  portrait — title glyphs 478..604, acrostic 632..843, rule 857..860,
  credit 875..897; whole block bottom 897 <= 920 (safe zone intact).
  Landscape — title 150..278, acrostic 315..555, rule 571..574,
  credit 591..616. Card durations still 10.000 s; title fade-in from
  3.2 s confirmed (title zone empty at t=3.0 s).
- Mac build note: cards are static inputs feeding only the join —
  plain build_all.py ep1-intro, NO cache-clear needed.
- Outro assets still carry the previous layout; Episodes 2-17 cards
  unchanged. Series rollout pending owner approval of this pilot.

- Nov 28, 2026 (title-first rollout follow-through): the series outro was mirrored to the new layout — the four outro assets' video streams are now bit-identical copies of the new intro stings with silent audio re-muxed (stereo 48 kHz / mono 44.1 kHz, 6.000 s); portrait credit bottom y=1112 -> y=897, landscape y=486 -> y=617. build_outro_portrait.py / build_outro_landscape.py geometry updated to mirror the new sting builders (verified by single-frame renders matching the intro stings' text bands exactly); pre-change outro builders + assets backed up in build-tools/pre-titlefirst-backup/. publishing/assets/ep1-reel-cover-introcard.png replaced with the 6.5 s frame of the NEW title-first portrait card (720x1280, 282,240 B, md5 ea48693629eb35f634662348a4455a6a — identical to this pilot's verified settled frame), ready to swap onto the live Reel.

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): EPISODE_HUES in build-tools/make_intro_cards.py now computes hue(n) = ((n-1) * 137.508) % 360. Ep1's rotation is 0.0° (series orange home base), so its regenerated intro cards are BYTE-IDENTICAL to the previous production cards (settled portrait frame pixel-identical, block ends y=897, 10.00 s). Cards feed only the join — no cache-clear needed.

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (0°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 30, 2026 (Italian dub recorded — Affectionate Suitcase): full Ep1 Italian dub recorded with Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), the owner's delegated Italian voice pick (Nov 30, 2026; audition #1 — see ep1-intro/dub-it/casting-it.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-it/spoken-script.it.md (adapted from script.it.md: acronyms as spaced letter names; em dashes to colons/commas; "S R G B" / "A P I" spaced; digits already in words in the source; beat 2 split 2a/2b at the English boundary), per-beat texts in dub-it/texts/, raw takes in dub-it/raw/, atempo fits in dub-it/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-it/fitted/. Studio track assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent tail. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
 QC: faster-whisper (small, it) sentence-exact on all 8 units, no silences >1.2 s, exact voice ID on every take. Tempo fits (IT raw / EN raw): beat1 1.102, beat2a 1.099, beat2b 1.097, beat3 0.992, beat4 0.984, beat5 1.074, beat6 1.095, beat7 1.135 — all inside the 0.85–1.15 comfort band; beats 4 and 6 were re-recorded at TTS speed 110 after natural takes ran 1.156 (kept as raw/beat4-take1.mp3 / raw/beat6-take1.mp3). Studio track: dub-it/ep1-intro-italian-audio-track.m4a (AAC 128k, 48 kHz stereo, language ita) — 206.133 s, exactly the published final's duration; integrated −15.91 LUFS incl. sting, spot ASR confirms beat 3 in its window.

- Nov 30, 2026 (Portuguese dub recorded — Adoring Flower): full Ep1 Portuguese dub recorded with Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k), the delegated Portuguese voice pick (Nov 30, 2026; audition #6 — the only candidate whose audition fit, 0.947, sat inside the comfort band, while the entire male bench fit 1.164–1.323; see ep1-intro/dub-pt/casting-pt.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-pt/spoken-script.pt.md (adapted from script.pt.md: acronyms as spaced letter names — "S R G B", "A P I"; em dashes to colons/commas; numbers already in words in the source; beat 2 split 2a/2b at the English boundary), per-beat texts in dub-pt/texts/, raw takes in dub-pt/raw/, atempo fits in dub-pt/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-pt/fitted/. QC: faster-whisper (small, pt) sentence-exact on all 8 takes, no silences >0.83 s, exact voice ID on every take, no false starts or repeats. Tempo fits (PT raw / EN raw): beat1 0.957, beat2a 1.106, beat2b 1.021, beat3 0.897, beat4 1.124, beat5 1.094, beat6 0.990, beat7 0.903 — all inside the 0.85–1.15 comfort band, no speed rescues needed; fitted durations match the English audio-umbrella files within 17 ms. Studio track: dub-pt/ep1-intro-portuguese-audio-track.m4a (AAC 128k, 48 kHz stereo, language por), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent 7.1 s tail — 206.133 s, exactly the published final's duration; 3,214,849 B; integrated −15.92 LUFS incl. sting, spot ASR confirms beat 3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Chinese dub recorded — Deliberate Pillar): full Ep1 Chinese (Simplified, Mandarin) dub recorded with Deliberate Pillar (avocado_v2:vd2_exacting_pillar), the delegated Chinese voice pick (Nov 30, 2026 — audition #1, fit 1.079; see dub-zh/casting-zh.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-zh/spoken-script.zh.md (adapted from script.zh.md: Simplified Chinese used as written — Latin tokens stay as Latin tokens, "sRGB", "lookdev", "API", "RGB"; NO spaced-letter respelling, unlike FR/ES; beat 2 split 2a/2b at the same sentence boundary as the English audio-umbrella files), per-beat texts in dub-zh/texts/, raw takes in dub-zh/raw/, atempo fits in dub-zh/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-zh/fitted/. This voice derails often on full-beat Chinese takes (repetition loops, mid-sentence stops, code-switching), so several beats were rescued with the pipeline's established methods: whole-take TTS --speed re-records (beat 1 at speed 114, fit 1.001; beat 7 at speed 117, fit 0.922) and, for beat 5, a fragment rebuild — sentence 2 ("相机和传感器对它的解读各不相同。") garbled in every whole take and was spliced from two ASR-verified fragments; rejected takes kept in raw/ (*.bak.mp3, beat5-groups/). QC: faster-whisper (small, zh) sentence-exact on all 8 beats after repair (verification note appended to dub-zh/asr-raw.log), no silences >1.0 s in the final raws, exact voice ID on every take. Tempo fits (ZH raw / EN raw): beat1 1.001, beat2a 1.049, beat2b 1.041, beat3 1.070, beat4 0.992, beat5 1.101, beat6 1.131, beat7 0.922 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 17 ms. Studio track: dub-zh/ep1-intro-chinese-audio-track.m4a (AAC 128k, 48 kHz stereo, language zho), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent 7.5 s tail — 206.133 s, exactly the published final's duration; 3,205,782 B; integrated −15.89 LUFS incl. sting, spot ASR confirms beat 4 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Dec 2, 2026 (Portuguese split into two tracks — owner decision): Portuguese is now TWO separate subtitle/script tracks, pt-BR and pt-PT. Audit of this episode's existing Portuguese: BRAZILIAN (você address, gerund progressives, "tela"/"arquivo"). The existing files were renamed script.pt-br.md and subtitles/intro.pt-br.srt; a new European variant was created by register adaptation (sentence segmentation and SRT cue timestamps preserved exactly): script.pt-pt.md (43 sentences) and subtitles/intro.pt-pt.srt (58 cues), plus a Studio-timing staged copy at ~/workspace/translation-rollout/subtitles/ep1-pt-pt.srt, ready to upload as "Portuguese (Portugal)". Pipeline updated: make_subtitles.py now carries PT_BR + PT_PT, and join_umbrella.py embeds 8 mov_text streams (en/es/fr/it/pa/pt-br/pt-pt/zh) in future builds. Dubs unchanged (the published Portuguese dub is the Brazilian text).

- Dec 2, 2026 (European Portuguese dub recorded — Adoring Flower): pt-PT counterpart of the Nov 30 Portuguese dub, recorded from script.pt-pt.md through the new dub-pt-pt/ folder (spoken-script.pt-pt.md, texts/, raw/, fitted/, assemble.py — same pipeline as dub-pt). All beats inside the 0.85–1.15 tempo band; assembled Studio track dub-pt-pt/ep1-intro-portuguese-portugal-audio-track.m4a matches the published final duration exactly. ASR QC (faster-whisper small, pt) confirms the European text throughout. Staged for the YouTube Studio upload (Portuguese (Portugal) audio track) in ~/workspace/translation-rollout/pt-pt-studio/ — NOT uploaded yet.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 12 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
