# Episode 20 — What is RGBM? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 20**. HDR-arc episode in the RGBM / BC6H pair
(owner direction, Dec 3, 2026), after Episode 19 (What is Dolby
Vision?) and before Episode 21 (What is BC6H?). 29-episode order,
Dec 4, 2026. Card hue follows the DISPLAY number: hue(20) = 92.7°
(golden-angle table in build-tools/make_intro_cards.py).

STATUS (Dec 4, 2026): BUILD-READY, VM-verified short of the finals.
Per the owner's Dec 4 steering, NO final encode was run on the VM:
the deliverable finals come from the owner's clean Mac rebuild —
`python3 clean_all.py ep20-rgbm` then the PATH-prefixed
`build_all.py ep20-rgbm`. Everything the Mac build needs is in this
folder and verified as listed below; `out/` is intentionally empty.

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep-rgbm-script-draft-2026-12-03.md; the draft's
header still calls it "Episode 19" — that is pre-renumbering, the
settled number is 20), used VERBATIM — diffed beat-by-beat against
script.md and panels.py NARR on Dec 4, 2026: all four beats match
exactly, no wording changes were needed in production (649 words,
4 beats: 1 HDR in an eight-bit texture · 2 The shared multiplier ·
3 Filtering the wrong numbers · 4 Where it earns its keep;
10/11/11/10 sentences). "R G B M", "R G B E", "H D R" and "G P Us"
are letter-spaced in the TTS text; DISPLAY carries RGBM / RGBE /
HDR / GPUs via panels._display replacements. The decode formula
(colour = stored × (alpha × max)) and the format history are
carried by the on-screen text in the clips only where the draft's
visual notes put them; the spoken text stays exactly as drafted.
Factual anchors are in source.md (RGBE = Greg Ward's Radiance
encoding, three 8-bit mantissas + one shared exponent byte; RGBM
swaps the exponent for a plain multiplier scaled against a
per-texture maximum chosen at encode time; filtering averages the
ENCODED values, so high-contrast edges fringe and mipmaps inherit
the error; beat 3's on-screen arithmetic is asserted in
make_clips.py's __main__: avg stored (0.600, 0.175, 0.088) × avg M
4.5 = wrong (2.70, 0.79, 0.39) vs decode-first average (4.10, 1.05,
0.525)).

Deviations: narration verbatim, none. ONE clip-source fix during
verification (see below): beat 4's phone outline struck through the
"mobile HDR" card label; the phone rectangle in make_clips.py was
shortened (y 220..420 → 220..368) and beat 4 alone re-rendered.

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 55.00 / 67.56 /
  68.04 / 61.00 s; fitted (atempo 0.92) 59.78 / 73.43 / 73.96 /
  66.30 s (141.5 / 146.3 / 136.3 / 145.7 wpm fitted — no dragged or
  false-start takes; ASR transcripts match the script).
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length; rendered + frame-verified on the VM Dec 4, 2026): beat 1
  — an HDR gradient with 0.4 / 6.0 / 24.0 readouts faces the 8-bit
  texture wall ("256 steps per channel", "stops at 1.0"); the
  divide animates (brightness bar 24.0 → 3.0, "÷ M"), the M = 8
  chip lands in the A texel slot beside R/G/B stored values, then
  at sampling the chip is read back, one multiply flashes
  ("stored × M → original brightness restored") and the bar
  springs back to 24.0. Beat 2 — RGBE (Radiance) and RGBM format
  cards side by side, the E tile flipping to M; the stored/decode
  lines with the formula panel "colour = stored × (alpha × max)";
  the maximum-range dial sweeping (max = 2 → 32 → back) while the
  brightness-ceiling line moves and the dark ramp bands, un-bands
  and clips; a hue strip whose brightness sweeps while its hue
  never moves. Beat 3 — bright (true 8.00/2.00/1.00, stored
  1.000/0.250/0.125, M 8.0) and dark (true 0.20/0.10/0.05, stored
  same, M 1.0) texel cards with the bilinear kernel on their edge;
  the hardware path (average stored, then decode) lands on the
  fringe pixel (2.70, 0.79, 0.39) beside the correct path (decode
  first, then average) at (4.10, 1.05, 0.53); the edge strip shows
  the fringe between bright and dark, with the mipmap glyphs
  inheriting the error. Beat 4 — three scene cards build up
  (lightmaps, light + reflection probes, mobile HDR — phone with
  bloom), each stamped "eight-bit textures only"; then the lit
  RGBM texel (R/G/B/M tiles, "HDR-ness is a convention: encoder +
  one shader multiply") stands beside the greyed half-float texel
  and BC6H block behind the "not available here" bar.
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets). Sentence counts 10/11/11/10;
  fitted speech ends 59.457 / 73.043 / 73.565 / 65.783 s.
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 85, fr 76, es 71, it 70, pt-br 72, pt-pt 69,
  zh 59, pa 67), all sentence-aligned 1:1 with the English
  (10/11/11/10 sentences per beat; make_subtitles asserts the
  per-beat counts), last cue ending at 274.04 s of speech inside
  the plain's 274.56 s. Translated scripts script.<lang>.md exist
  for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header; Spanish
  neutral tú, no voseo; pt-BR and pt-PT genuinely distinct).
  NO Hindi track (Ep9/Ep13 precedent; Hindi is the owner's
  separate call). Translated DUBS were not recorded (separate
  later step, series-wide).
- Intro/outro cards at hue 92.7° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first; frame-verified in both orientations).
- TAIL_PAD = {1: 0.40, 2: 0.34, 3: 0.34} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.33 / 0.39 / 0.39 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep9) — never bare digital
  silence. Beat 4 is last: no pad.
- Build products present in this folder: `headers/` holds all 8
  header PNGs and `panels/` holds beat1.ass only — headers and
  .ass files are regenerated by build_umbrella.py / panels.py on
  every build, so the Mac rebuild recreates the rest. The
  `audio/` folder's four 1-second files are unused template
  placeholders; the chain reads `audio-umbrella/` only.

## Audio-chain fixes inherited from Ep9's build_umbrella.py
Kept exactly as the model episode: loudnorm PTS fix
(`apad,atrim,apad=whole_dur` — sample-exact segment narration),
graph-trimmed streams with 0.3 s of mux headroom (no dropped AAC
tail frames), portrait audio led by `aresample=48000:async=1` +
asetpts rebase, and plains assembled by DECODING (assemble_plain —
never stream-copy concat). The compressor + measured loudnorm +
residual-trim chain targets −16 LUFS / TP −1.5.

## Dec 4, 2026 — production + VM verification (build-ready)

Timeline (fitted, from timings.json + TAIL_PAD): segments 60.18 /
73.77 / 74.30 / 66.30 s; expected plain 274.56 s both orientations;
expected with-intro-outro final ≈ 291.6 s (10.00 s card + plain +
1.0 s end hold + 6.00 s outro). Chapters: 0:10 HDR in an eight-bit
texture / 1:10 The shared multiplier / 2:24 Filtering the wrong
numbers / 3:38 Where it earns its keep (chapters.md — verified
against the fitted timeline, starts rounded to the nearest
second).

Encode chain proven on ONE beat's real segment (per the owner's
no-VM-finals steering): beat 1's landscape segment built in /tmp
through build_umbrella.py's own functions and ffmpeg recipe —
60.22 s container (60.183 s graph-trimmed), h264 + AAC stereo
48 kHz, integrated loudness −15.99 LUFS (TP −3.32 dBTP); its
portrait segment (blurred pad + persistent banner + burned
captions) built the same way — 60.20 s, −16.01 LUFS (TP
−3.48 dBTP). Fitted narration alone also measures −16.00 LUFS.
Test join (intro card + test segment, stream copy) embedded
exactly 8 mov_text subtitle streams via join_umbrella.embed_subs
(eng first/default, spa, fra, ita, pan, por ×2, zho); joined
duration 70.24 s, video/audio within 0.07 s. Frame-verified from
the RENDERED clips and test segments, both orientations: beat 1
wall/divide/sampling scenes, beat 2 format cards + formula panel
+ dial/banding + hue strip, beat 3 texel cards + wrong/right
paths + edge/mipmap scene, beat 4 scene cards + family panel;
portrait persistent banners inside the x 72..648 safe zone,
burned captions white in the MarginV 330 zone (caption box
y 858..975, clear of the 437..842 content band); intro/outro
cards at hue 92.7°. ONE collision found and fixed: beat 4's phone
outline struck through the "mobile HDR" label — phone rectangle
shortened in make_clips.py (y2 420 → 368), beat 4 re-rendered
only (1,992 frames, 66.40 s) and re-verified clean. A stray
loudnorm probe file (.lnprobe-1922.m4a, left by the recording
session) was deleted from the folder root. NOT LAUNCHED — launch
is the owner's call. The owner's Mac rebuild owns the deliverable
finals: `python3 clean_all.py ep20-rgbm` then the PATH-prefixed
`build_all.py ep20-rgbm`. Mac sync: script.md was written to the
Mac by device files.write on Dec 4, 2026 and byte-verified by
read-back (4,878 B — the Mac was online); the remaining inputs
flush via the dashboard cron / the owner's rebuild.

## Dec 6, 2026 — Folder renamed

Folder renamed ep20-rgbm → ep21-rgbm so the folder slug matches the episode number (Ep21), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 59 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).


## Dec 14, 2026 — Cinematic plate rework, beats 1 and 4 opening phases (test segments only)

Per the owner's cinematic-footage-first ruling (Dec 14, 2026) and the
approved Ep22 proof shot: the generated probe plate (chrome reflection
probe on a stone pedestal in a sun-drenched courtyard, 1280x720,
24 fps, 10 s) is copied into clips/plate-probe.mp4 and now carries the
opening phase of beat 1 (t < A[5]) and of beat 4 (t < A[5]), read
through a PlateReader (ffmpeg rawvideo pipe, PIL + numpy + stdlib
only) and ping-ponged so there is no loop join — beat 1 at 0.55x,
beat 4 at 0.45x. make_clips.py only; beat 1's divide/sampling phases,
beats 2-3 and beat 4's family phase are byte-identical to before
(verified).

Overlays on the existing cues: beat 1 keeps its title and the gold
value callouts (24.0 / 6.0 / 0.4, dark-stroked) on the environment;
the 8-bit wall becomes text over a soft bottom gradient band ("An
ordinary 8-bit texture — 256 steps per channel", "Stops at 1.0 —
everything brighter clips", the trick line). A matching top gradient
band keeps the titles legible where the plate's orbit swings sun
flare through the title zone. Beat 4's three scene cards become
compact chips (Lightmaps / Light + reflection probes / Mobile HDR,
each with its "Eight-bit textures only" stamp) over the band, with
the two GPU lines kept verbatim beneath them.

Clips re-rendered on the VM: beat1.mp4 60.27 s / 4,887,335 B (was
606,345 B), beat4.mp4 66.40 s / 5,728,653 B (was 563,477 B) — clip
durations unchanged. Full-episode test segments in
~/workspace/ep22-rgbm-testCINE/: landscape plain 274.602 s /
34,208,396 B, portrait plain 274.633 s / 26,908,757 B (plains exclude
the ~17.0 s title/sting wrapper; 274.602 + 16.998 = 291.60 s, the
episode's exact total). Frame-verified from the built segments:
beat 1 plate + callouts + wall lines, divide phase unchanged, beat 4
chips + GPU lines, beats 2-3 diagrams untouched, portrait derivation
correct. NOT in the staged cut — the Mac rebuild owns the finals;
verdict pending the owner's review of the test segments.

## Dec 19, 2026 — Renumbered: Episode 22 → Episode 21

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so RGBM is now Episode 21. Folder renamed
ep22-rgbm → ep21-rgbm (two-phase rename); in-folder slug references
updated throughout. Intro and outro cards regenerated at the new
number's golden-angle hue, 230.2° (was 7.7° at Episode 22).
Rebuilt on the VM the same day (owner away from his Mac; VM builds
authorized for now): landscape 291.633 s, portrait 291.641 s,
8 subtitle tracks (pt-BR/pt-PT split) — on the established totals.
Earlier entries in this manifest keep the old number/slug as
written at the time.
