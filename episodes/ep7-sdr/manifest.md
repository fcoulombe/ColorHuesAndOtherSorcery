# Episode 7 — What is SDR? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py`, then `python3 build.py`, then
`python3 make_subtitles.py` here to rebuild everything into `out/`.

## SOURCE-QUALITY note
The source tab ("SDR") is THIN: three short sections (SDR definition,
sRGB, sRGB transfer function) plus link stubs. The episode is therefore
built at the length the material supports — ~315 words, 4 beats, plain
landscape runtime 115.3 s (~1:55) — with NO padding and NO invented
material. Beat 2 (gamma) is explicitly framed in the narration as a
pointer to Episodes 5/6 rather than a re-teach, because the source only
states that SDR uses the gamma curve / BT.1886.

## Inputs
- `source.md` — verbatim manuscript (Doc "SDR" tab). Do not edit.
- `script.md` — narration per beat, paraphrased from source.md (never read
  verbatim). ~315 words, 4 beats. Spaced spellings for TTS ("S D R",
  "s R G B"); panels.py DISPLAY carries the caption text.
  Beats: 1 Standard Dynamic Range · 2 Gamma · 3 sRGB ·
  4 sRGB Transfer Function (headers use the Doc's subheads).
- `clips/beatN.mp4` — 1280x720, 10 s, ALL programmatic (`make_clips.py`,
  PIL, 15 fps) — zero generated videos used:
  - beat1: log brightness scale — SDR bar fills 0.1 → 100 cd/m² against a
    longer ghosted HDR scale (Episode 16 setup, not taught); ratio
    readout counts to ≈1,000:1; Rec.709/sRGB gamut chip.
  - beat2: gamma encode curve (γ 1/2.2) and BT.1886 display curve traced
    side by side; "gamma in depth → Episodes 5 & 6" pointer chip.
  - beat3: timeline 1996 (HP + Microsoft) → IEC 61966-2-1 → HDTV
    conditions; browser window where an untagged image gets its
    "assumed: sRGB" tag.
  - beat4: sRGB decode curve (exact piecewise function: linear toe
    v/12.92 below 0.04045, ((v+0.055)/1.055)^2.4 above) traced over a
    dashed pure-γ2.2 ghost; toe highlighted in red; magnifier inset
    (×25) animates in; 8-bit code strip 0–255 with codes 0–19 bracketed.
  - Beat → clip assignment: identity (1→1 … 4→4). text-baked: no
    (all text is programmatic PIL, re-renderable per language).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Raw durations:
  25.97 / 24.17 / 29.47 / 26.40 s. Regenerable from script.md.
- Series assets (shared, in `../../episode/`): sting/outro MP4s (48k
  versions), cover `../../cover-page-image.png`.

## Build (build.py)
Mirror of ep1-intro/build.py + ep6 header pattern:
1. Per beat: loop the clip to the narration length, narration slowed
   (atempo 0.92), programmatic topic header overlaid for the first ~2.9 s
   (inside the beat's duration) → `out/seg/segN.mp4` (1280x720, stereo
   48 kHz). Segment durations: 28.23 / 26.30 / 32.07 / 28.70 s.
2. Concat → `out/ep13-sdr-episode-landscape.mp4` (115.32 s); sting + 2.5 s
   title card (EP_LABEL "EPISODE 13", EP_TITLE "What is SDR?") prepended
   via -48k stream-copy concat → `-with-intro.mp4` (123.86 s); + outro →
   `-with-intro-outro.mp4` (129.86 s).
3. Portrait (NEW pattern): NO persistent panel — blurred-pad fill of the
   full 720x1280 frame, topic header briefly at each beat start, burned-in
   captions (.ass, word share, from panels.py) →
   `out/ep13-sdr-episode-portrait-native.mp4` (115.32 s) and its
   `-with-intro` / `-with-intro-outro` versions.
4. `panels.py` serves captions only (DISPLAY text + write_ass).

## Subtitles (make_subtitles.py)
Sentence-aligned 1:1 translations (fr/es/it/pt/zh/pa, machine-drafted,
native review recommended) in `script.<lang>.md`; SRTs in
`subtitles/ep13-sdr.<lang>.srt` for all 7 languages. Timing: word-share
within each beat (character count for zh) over the plain-build segment
durations. Verified: 21 cues per language (7+3+6+5 sentences), every
file's last cue ends at 00:01:55,300 = the plain episode duration.

## Verification (Nov 26, 2026)
- All 6 outputs: video duration == audio duration (single muxed stream,
  probed), audio stereo (channels == 2), 48 kHz; landscape 1280x720,
  portrait 720x1280. Portrait segment durations match landscape exactly.
- volumedetect on landscape with-intro-outro: windows 0–12 s (sting)
  mean −17.8 dB, 30–50 s mean −31.7 dB (max −9.0), 95–115 s mean −31.1 dB
  (max −10.6), 118–129 s (outro) mean −18.8 dB — no silent windows.
- Frame grabs in `verify/`, viewed: land-beat1 (brightness scale, ratio,
  gamut chip all correct), land-beat4-a / land-beat4-b (5 s apart: curve
  fully traced + toe inset + code strip phase vs mid-trace on the loop —
  animation states differ as expected), port-beat1, port-beat4 (blurred
  pad + captions, no panel).

## Mac sync
SYNCED Nov 26, 2026 — the parent re-ran this sync once the Mac was reachable; every file listed below was written and byte-confirmed. (Original attempt during production failed because the device service was unreachable — device-database pool timeout; one retry made per the owner's sync policy, then parked.) Files synced to
`/Users/fcoulombe/src/ColorScienceBook/episodes/ep13-sdr/` (all <50 MB,
intermediates excluded): script.md, script.fr/es/it/pt/zh/pa.md,
panels.py, make_clips.py, build.py, make_subtitles.py, finish_build.py,
finish_titles.py, manifest.md, clips/beat1–4.mp4, audio/beat1–4.mp3,
headers/*.png (8), panels/beat1–4.ass, subtitles/ep13-sdr.*.srt (7),
title-landscape.mp4, title-portrait.mp4, out/*.mp4 (6).

## Known issues / imperfections
- Build interruption: the first `build.py` run was killed by a service
  restart (SIGTERM) during portrait segment 4. The remaining steps were
  completed by `finish_build.py` (pseg4 + portrait concat) and
  `finish_titles.py` (title cards + joins) with identical parameters;
  finish_titles.py caches the deterministic title-card cover base once
  instead of per frame (build.py's per-frame recompute took ~17 s/frame
  on the shared CPU) — output pixels identical. build.py remains the
  canonical from-scratch entry point.
- Beat 4's code strip and later animation phases repeat with the 10 s
  clip loop under the 28.7 s narration (series-standard looping).
- In portrait, beat 1's "color: Rec.709 / sRGB gamut" chip sits close to
  the right edge of the centre band (fully legible in the viewed grab).
- The toe highlight on the main curve is physically tiny (the toe spans
  only the first ~4% of the signal range) — the ×25 inset carries the
  explanation, as designed.
- Translations are machine drafts; a native-speaker pass is recommended
  before publishing (series-standing note).

## Animation redesign — Nov 26, 2026 (user: "Ep13 needs much cooler animation too")

All four clips redesigned and re-rendered programmatically (PIL → ffmpeg)
at 30 fps (was 15 fps), FULL segment length per beat — no looping.
make_clips.py rewritten; old clips backed up as beatN-15fps.bak.mp4 in
this folder. Narration, headers, panels and subtitles untouched by this
redesign. Header band kept clear in every clip; no baked-in titles.

- Beat 1 (Standard Dynamic Range): stylized CRT in a dim room powering on
  (vertical-squeeze turn-on) with a sunset test image + colour bars, warm
  light spilling into the room and pooling on the floor. Log brightness
  meter animates 0.1 → 100 cd/m² with a live readout; "black ≈ 0.1",
  "peak ≈ 100", count-up "100 ÷ 0.1 ≈ 1,000 : 1 — the whole range";
  Rec.709 / sRGB gamut-triangle badge fades in last.
- Beat 2 (Gamma): a beam of light travels along the encode curve
  v^(1/2.2) drawn in light; below, the signal strip's step boundaries
  warp live with the beam (shadows stretched, highlights compressed),
  greys cross-fading continuously; chip "BT.1886 — the display
  reference" lands as the beam reaches the end.
- Beat 3 (sRGB): browser window fades in, 12 colourful image tiles flood
  in staggered; the one grey "?" untagged tile pulses with a dashed gold
  border, then colourises as an "sRGB (assumed)" tag snaps onto it.
  Timeline chips: "1996 — HP + Microsoft", then "IEC standard".
- Beat 4 (sRGB Transfer Function): the TRUE sRGB decode curve traces
  (linear toe slope 1/12.92 below 0.04045, ~2.4 power above); pure-γ 2.2
  dashed ghost overlays it; a magnifier travels to the near-black corner
  and a ×25 inset opens showing the straight red "linear toe" vs the
  crushing ghost; below, the darkest 20 code values as steps — even and
  gold-capped on sRGB, the first 8 crushed into one blob on pure γ.
  Labels: "linear toe", "sRGB keeps them distinct".

Verification (VM rebuild of the plain cuts, Nov 26–27, 2026): landscape
130.954 s, portrait 131.021 s; video == audio within ~6 ms in both;
AAC stereo 48 kHz in both. Frame grabs checked at beat starts / mid /
final states in both orientations: colourful, legible, no overlaps,
header band clear.

NOTE — beat 4 narration was replaced mid-task by another actor (not this
redesign): at 01:24 the old take was backed up as beat4-repeat.bak.mp3
(29.040 s) and at 01:28 a new take (30.288 s) was installed as
audio-umbrella/beat4.mp3 and already Mac-synced. Beat 4's clip was
therefore re-rendered at the new full length (990 frames, 33.00 s) and
the episode is ~1.3 s longer than the 129.654 s baseline solely from
that narration swap. Beat-4 subtitle timings (word-share estimates) may
need a re-check against the new take — flagged to the parent agent.

Sync: make_clips.py (33,160 B) + clips/beat1.mp4 (343,298 B),
beat2.mp4 (437,070 B), beat3.mp4 (440,839 B), beat4.mp4 (353,689 B)
written to the Mac (episodes/ep13-sdr/...) and byte-verified Nov 27, 2026.

NARRATION FIX — beat 4 repeated-fragment bug (user report Nov 26, 2026:
"in ep13, around 2:02, the voice repeats a bit of text"). Diagnosis by
ASR (faster-whisper small+base) + waveform energy analysis of the old
audio-umbrella/beat4.mp3 (29.040 s): the TTS take contained a spurious
false-start fragment right after "That toe matters." — a mangled first
attempt at "Without it," (base-model ASR reads it as "With that") at
raw 13.40–13.78 s, followed by ~1.47 s of dead silence, then the real
"Without it," at 15.25 s and the sentence continuing normally. In the
with-intro-outro file the fragment lands at ~2:02.6 — exactly the
user's timestamp. Same TTS failure family as the dragged takes
(Ep9 beat 4, Ep14 beat 2). Beats 1–3 transcribed clean, word-exact
against script.md/panels.py (panels NARR matches script.md on all
four beats); no other repeats or missing words anywhere.
Fix: beat 4 re-recorded whole with Rueful Umbrella
(avocado_v2:vd2_somber_umbrella) from the exact panels.py text —
new take 30.288 s, MP3 24 kHz mono like its siblings, ~170 wpm in
family with beats 1–3, ASR-verified word-exact, "Without it," occurs
once, zero silences >=0.8 s. Defective take preserved at the episode
root as beat4-repeat.bak.mp3 (251,262 B).
Rebuild/verification (VM, with the clips redesign's final clips —
beat 4's clip re-rendered full-length 33.00 s at 01:56 UTC): plain
cuts rebuilt — landscape 130.954 s, portrait 131.021 s (baseline
129.654 s; +1.30/+1.37 s solely from the longer clean take). Video
vs audio stream durations within 6 ms on both; h264 + AAC stereo
48 kHz; full decode passes with zero errors. Beat-4 windows of BOTH
final plain cuts re-transcribed end-to-end: text exact, the repeat
is gone ("Without it" once at 114.5 s plain / 124.5 s in the joined
file). make_subtitles.py re-run: 21 cues x 7 languages, last cue
ends 00:02:10,933. NOTE: the build's title-card step did not
re-render on the VM (process killed under multi-worker memory
contention after both plain cuts completed); the existing title
files (Nov 26 14:10/14:13) are unaffected by narration and the local
build_all regenerates them. Production build is the user's local
build_all.py ep13.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 15 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

## No-progressive-reveal pass (Nov 27, 2026, visual standard #12)

The Ep16 treatment, approved series-wide by the owner Nov 27, 2026.
Audit of every timed element in make_clips.py (~14 flagged hits,
27 line-level items). Classification: (a) withheld readable content
-> present whole from frame 1; (b) genuine demonstration -> kept as
motion. Narration, script, subtitles UNCHANGED. Portrait has no
separate clip source: the build derives it from the landscape
segments (blurred pad), so this one pass covers both orientations.

Beat 1 (CRT / brightness / ratio):
- (a) "Black ≈ 0.1 cd/m²" (was fading in at 5.0 s) -> frame 1.
- (a) "Peak ≈ 100 cd/m²" (was 12.6 s) -> frame 1.
- (a) Ratio readout (was counting up 1 -> 1,000 from 14.0 s) ->
  static final "100 ÷ 0.1 ≈ 1,000 : 1" from frame 1.
- (a) "— the whole range" (was 18.6 s) -> frame 1.
- (a) Rec.709 / sRGB gamut badge (was fading in at 21.5 s) -> frame 1.
- (b) CRT power-on (from 1.2 s): the power-on IS the CRT concept. Kept.
- (b) Meter fill 6–13 s + transient live value readout: brightness
  rising on a scale whose endpoints are labeled from frame 1. Kept.

Beat 2 (Gamma / BT.1886):
- (a) Gamma curve self-trace (0.5–4.0 s) -> whole curve drawn from
  frame 1; the beam travel remains the demonstration.
- (a) "Gamma" plot label (was 3.6 s) -> frame 1.
- (a) Caption "Shadows stretched — highlights compressed" (was
  appearing at ~55% of the beam travel, ~12.9 s) -> frame 1.
- (a) "BT.1886 — the display reference" chip (was 16.4 s) -> frame 1.
- (b) Beam travelling the curve while the signal strip re-spaces
  (4.2–15.7 s): the re-spacing IS gamma's effect. Kept.

Beat 3 (sRGB / browser gallery):
- (a) Browser shell incl. URL text (was fading in 0.6–2.4 s) -> frame 1.
- (a) Chip "1996 — HP + Microsoft" (was 0.8 s) -> frame 1.
- (a) Chip "IEC standard" (was 13.5 s) -> frame 1.
- (a) "sRGB (assumed)" tag (was snapping on at 25.4 s with a scale
  bounce) -> now rides in WITH its tile on the tile's own fly-in
  timing (fully present ~7.2 s) at rest scale/position. The beat's
  payoff label is readable for the remaining ~30 s.
- (b) Tiles flying in staggered (2.2–9.4 s): the gallery assembling;
  slot outlines are in the shell from frame 1. Kept.
- (b) Untagged tile colourising 27–29 s: the demonstration of
  "assumed sRGB" taking effect, synced to the narration sentence
  that states it. Kept. (The dashed pulse 19–26.6 s and the solid
  outline after are a highlight, which the standard allows.)

Beat 4 (sRGB transfer function):
- (a) sRGB curve self-trace (0.4–4.6 s) -> whole curve from frame 1;
  the travelling glow head is kept as an accent.
- (a) Pure γ 2.2 ghost curve (was fading in at 5.0 s) -> frame 1.
- (a) "sRGB curve" label (was 4.4 s) and "Pure γ 2.2 (ghost)" label
  + leader line (was 6.4 s) -> frame 1.
- (a) "Near black, magnified" inset panel (was fading in at 11.0 s)
  -> frame 1.
- (a) Darkest-20 code steps: heading (was 16.6 s), both bar rows
  staggered in code-by-code (17.2–24.5 s), "sRGB keeps them
  distinct" (was 19.0 s), closing line (was 24.5 s) -> the whole
  diagram static from frame 1 (the Ep16 counting-bars pattern).
- (b) Magnifier travelling to the toe (9–12 s) + red toe emphasis:
  zooming into the toe is the explanation; the toe itself is part
  of the curve, visible from frame 1. Kept.

Re-render: all 4 clips at 30 fps, full segment length (32.23 /
28.77 / 37.27 / 33.00 s — identical lengths to the previous clips).
Pre-pass clips preserved at the episode root as
beatN-pre-noreveal.bak.mp4; pre-pass script as
make_clips-pre-noreveal.py.bak.
Rebuild verification (VM, build_umbrella.py): plains rebuilt —
landscape 130.967 s, portrait 131.021 s, bit-identical durations
to the pre-pass plains on disk (segment lengths are fixed by the
unchanged narration; the 130.954 s figure in the Nov 26 note is
the same cut measured before the loudness rebuild — a 13 ms
container-rounding difference, not a content change).
Frame grabs from the BUILT plains (start/mid/end per beat,
landscape + portrait mids) in verify/noreveal/: every fixed beat's
page is complete in its start frame (under the build's 2.9 s topic
header); beat 1 mid shows the power-on/fill demonstrations playing
over the readable page; beat 3 end shows the colourised payoff with
the tag in place.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-524, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 210.1° (accent lands at ~237.8° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (210.1°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — beat-join tail fix (owner-reported: sRGB → sRGB Transfer Function "sound gets cut")
Series beat-join audit (build-tools/beat-join-audit.md) measured this join as the joint-worst in the episode: beat 3's segment had a 0.00 s tail (narration energy still present in the final 50 ms, RMS −47 dB — the last word's decay was truncated) and the join had 0.11 s of air. Root cause: build_umbrella.py set the segment duration to exactly the fitted narration length (raw take / ATEMPO) with no padding; beat 3's raw take simply ends flush. Fix at the source: TAIL_PAD {3: 0.700} in build_umbrella.py (segment = fitted narration + pad, audio chain gains apad, visual fills via the existing loop_fc). Verified on a VM test build: beat-3 tail 0.00 → 0.73 s, join air 0.11 → 0.84 s; the assembled plain carries a real 0.85 s silence at the join; segment durations otherwise unchanged. Subtitles: make_subtitles.py probes the built segments for its cumulative offsets, so the +0.70 s flows through automatically (first beat-4 cue at 00:01:38,713 = the new cumulative offset, verified against the plain). Owner rebuild: clean_all + build_all ep13-sdr.

## Nov 28, 2026 — series reorder: this episode is now Episode 7 (was 13)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 105.0°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 7" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Nov 30, 2026 — rework: beat 4 rewritten, beats 5–6 added (owner direction)
Owner direction while reviewing the pre-launch cut: the sRGB → sRGB Transfer Function transition still sounded cut; beat 4 explained only the linear toe; and the episode gained a graphics-API chapter (the same substance was added to the manuscript's SDR tab the same day).

**Item A — beat 3→4 join verdict: the fitted beat-3 take is CLEAN; no repair made.** Fine-grain inspection of the raw take (audio-umbrella/beat3.mp3, 34.200 s, no music bed in the measurement): ASR (faster-whisper small, word timestamps) confirms the final sentence is complete, last word "sRGB." at p=0.99; 5 ms RMS shows the final phoneme decaying from ≈−32 dB to below −60 dB over ~30 ms (34.035→34.065 s) — the same decay profile as the inter-letter gaps inside the same take; max sample-to-sample jump in the last 1.5 s is 0.061 at 33.334 s (mid-speech, not at the end); the take sits on its noise floor (≤−59 dB) from 34.065 s to file end. The Nov 28 truncation lived in the fitted SEGMENT (cut at exactly the fitted length), not in the take; the 0.700 s pad already cured it, and the join re-verified at 0.892 s of air in the new build (below).

**Beat 4 rewritten** around the full piecewise definition, both directions: decode V ≤ 0.04045 → L = V/12.92, above → ((V + 0.055)/1.055)^2.4; encode is the inverse with the 0.0031308 threshold; the two thresholds are one point seen from both sides; overall ≈ gamma 2.2 but NOT a pure power curve and not plain 2.4; the toe exists because a pure power curve's slope → ∞ at zero (the linear segment fixes the slope at 1/12.92; constants chosen so the segments meet with matching value AND slope; darkest ~20 code values kept usable at 8 bits). Re-recorded with Rueful Umbrella (old take kept as audio-umbrella/beat4-pre-rewrite.bak.mp3), ASR QC sentence-exact, all constants verified in the transcript. Visuals rebuilt to match: full curve with both segments distinguishable, pure-γ2.4 dashed comparison, join point marked "V = 0.04045", near-black magnifier in the ENCODE direction (the infinite slope lives there) with threshold 0.0031308, DECODE/ENCODE formula panels with gold emphasis borders following the narration, darkest-20 code-steps panel. New beat 4: fitted segment 99.473 s.

**Beat 5 — "sRGB Texture Sampling" (new).** Hardware decode on sample; the WHY framing up front: the sRGB formats exist so the piecewise conversion is never hand-written in shader code (hand-rolled versions cost instructions and usually cheat with a plain 2.2/2.4 power curve, which is not the exact function and drifts near black, where the toe matters; the hardware path does the true conversion exactly, for free). On-screen format chips: VK_FORMAT_R8G8B8A8_SRGB · MTLPixelFormatRGBA8Unorm_sRGB · DXGI_FORMAT_R8G8B8A8_UNORM_SRGB (the API trio is Vulkan / Metal / Direct3D per the owner's same-day correction, applied everywhere — narration, on-screen text, translations, subtitles). Filtering (bi/trilinear, aniso) averages in linear: programmatic 16×8 texel grid with a hard edge, a gold 2×2 kernel sweeping during the filtering sentences (ASR-measured window 0.550→0.765 of the fitted segment), twin profile plots drawn progressively (linear correct vs encoded too dark). Rule panels: COLOR textures → sRGB format; DATA textures (normal/roughness/metalness/masks) → plain UNORM. Fitted segment 114.651 s.

**Beat 6 — "sRGB Framebuffer Blending" (new).** sRGB render target/swapchain: shading stays in linear, hardware encodes on write; Vulkan and Metal hand you an sRGB swapchain directly; Direct3D usually keeps the swapchain itself plain and you render through an sRGB render-target view (same encode on write, same linear blending). Blending path: decode stored pixel → blend in linear → re-encode; programmatic demo — a translucent fragment slides in over a bright gradient (ASR-measured: slide 0.46→0.61 of the fitted segment), honest per-column blend math, the encoded-space version darker with a 7 px fringe; right-side write-path pipeline lighting up step by step (Stored sRGB 0.74 → Decode linear 0.51 → Blend in linear → Encode store sRGB 0.63); MSAA resolve averages in linear on sRGB targets. Fitted segment 85.957 s.

**Joins.** TAIL_PAD is now {1: 0.320, 2: 0.240, 3: 0.700, 4: 0.390, 5: 0.390} in build_umbrella.py, mirrored in make_clips.py so clips render at full segment length (no loop wrap). Measured on the built landscape final (silencedetect −40 dB, audit method): 1→2 0.792 s · 2→3 0.775 s · 3→4 0.892 s · 4→5 0.901 s at pad 0.400, pad then trimmed to 0.390 (≈0.89 s) · 5→6 0.823 s — all five joins inside the 0.70–0.90 s band.

**Totals.** Segments 32.459 / 28.940 / 37.874 / 99.473 / 114.651 / 85.957 s; plains 399.409 s landscape / 399.488 s portrait (VM verification build); finals with intro/outro 416.433 s / 416.533 s, 7 subtitle streams each. Chapters: 0:00 Intro / 0:10 Standard Dynamic Range / 0:42 Gamma / 1:11 sRGB / 1:49 sRGB Transfer Function / 3:28 sRGB Texture Sampling / 5:23 sRGB Framebuffer Blending. Subtitles regenerated in all 7 languages (EN 116 cues; sentence counts aligned [7, 3, 6, 13, 14, 11] in every language); Studio SRT rebuilt (+10 s shift). audio/beat5.mp3 + audio/beat6.mp3 added as copies of the umbrella takes so umbrella_record.py's count assert holds. Old beat 5/6 takes kept as audio-umbrella/beat5-pre-d3d.bak.mp3 / beat6-pre-d3d.bak.mp3. Production code is PIL + numpy + stdlib only (no matplotlib), so the owner's Mac runs the whole chain: make_clips.py first (renders all six clips at full segment length), then the standard clean + build.

## Dec 1, 2026 — polish from the owner's mobile preview: beat 5 checkerboard demo, beat 6 alpha-ramp redesign, "gamma space" terminology
Two pieces of owner feedback on the reworked cut (Nov 30, 2026, previewing the portrait final on mobile), applied together so one rebuild covers both beats. Narration, subtitles, segment durations and joins are all UNCHANGED — both fixes are visual/wording-only, at the source in make_clips.py.

**Beat 5 — checkerboard averaging demo replaces the twin filtering profiles.** Owner: "a nicer show of linear filtering is with checker averaging brightness properly... better than a graph." The two profile plots (linear vs encoded filtering of the gradient/edge field) are gone. In their place, inside the same two frames: a black/white checkerboard patch that first minifies (cells shrink 36 px → 4.5 px) and then converges cell-by-cell to the average, beside a result swatch that fades to the settled average with its value on it. Top (linear): cells are linear 0 / 1, mixed toward the 0.5 linear average and re-encoded — settles at 188, labelled "black 0 · white 1 → 0.5 linear → ≈ 188". Bottom (gamma space): the encoded codes are mixed toward 0.5 — settles at 128, labelled "codes averaged → 128 · only ≈ 0.21 linear". The demo runs in the same ASR-measured filtering window as before (0.545→0.770 of the fitted segment), sharing it with the unchanged 2×2 kernel sweep over the texel grid; after the window the settled state holds. Narration verdict: beat 5's script never referenced the graph (it only says averaging works in linear and encoded averages come out too dark), so the take is untouched and the visual was retimed to the existing ASR window only. Verified on VM test segments built through build_umbrella's own chain: settled patch greys measure 187 (top) / 128 (bottom) in the encoded segment; portrait frame legible, captions clear (verify-checker-alpha/).

**Beat 6 — terminology + blend comparison redesigned as an alpha ramp.** On-screen label "Blended in encoded space — too dark, with a fringe" → "Blended in gamma space — too dark, with a fringe" (owner: "This one should say blend in gamma space"). Same wording applied to beat 5's bottom frame title ("Filtered in encoded values" → "Filtered in gamma space") — same concept, on-screen only. The NARRATION still says "encoded" (beat 6: "Blend in encoded space instead, and translucent overlaps come out too dark..."; beat 5: "Filter the encoded values instead...") — NOT re-recorded or edited; flagged for the owner's decision. Animation: the one-shot fragment slide-in (0.46→0.61, then static) is replaced by a translucent fragment (encoded 0.92/0.35/0.22) over the right part of the gradient whose alpha ramps 0 → 0.60 → 0 in a 5 s loop for the whole beat, IDENTICAL in both panels (single "α" readout, top-right of the linear panel — the gamma panel's long title leaves no room for its own). The linear panel blends honestly in linear and stays clean; the gamma panel blends on the codes, visibly darker (measured at α 0.60: overlap G 132 vs linear's 144, B 108 vs 129) with a 16 px fringe band at the overlap's left edge that deepens with alpha (fringe pixel 84/55/49 vs 215/141/141 at the same spot in the linear panel). The background strip is now a full-width bright gradient (the old dim "off-screen" zone belonged to the slide design). The write-path pipeline and its values are unchanged (Stored sRGB 0.74 → Decode linear 0.51 → Blend in linear → Encode store sRGB 0.63).

**Durations:** none — seg5 114.651 s / seg6 85.957 s targets exactly as the Nov 30 build (test segments measured 114.667 / 85.967 with the usual container rounding); clips re-rendered at identical lengths (beat5 114.73 s, beat6 86.03 s). Mac rebuild: make_clips + clean_all + build_all ep13-sdr (clean mandatory — clip content changed at identical durations). Episode remains NOT LAUNCHED; the ~/workspace/ep7-publish/ copies are still the stale pre-rework finals.

**Polish rebuild VERIFIED — Nov 30, 2026, 23:10 EST scheduled check.** Owner's Mac rebuild (started 22:45 EST, make_clips + clean_all + build_all ep13-sdr) landed: Mac finals in episodes/ep13-sdr/out/ modified 22:49:52 EST (landscape, 14,071,677 B) and 22:50:06 EST (portrait, 14,125,841 B). Both pulled to the VM and verified FULL PASS: durations 416.433 s landscape / 416.533 s portrait (exact), 1280×720 / 720×1280, 7 subtitle streams each. Beat 5 settled frame (t=300 s): linear averaged panel measures 187 grey, gamma panel 128, labels "black 0 · white 1 → 0.5 linear → ≈ 188" and "codes averaged → 128 · only ≈ 0.21 linear" verbatim. Beat 6: label "Blended in gamma space — too dark, with a fringe" verbatim, pipeline 0.74 → 0.51 → 0.63 unchanged, at α 0.60 (t=336 s) the gamma panel shows a dark fringe strip (pixel ≈125/85/78 vs 209/158/159 in the linear panel at the same spot) and is visibly darker. Portrait: persistent titles inside x 72..648 (beat 5 title x 139–579, beat 6 title x 98–620), captions clear. Evidence frames + verification.txt in ~/workspace/ep7-verify-polish/. ~/workspace/ep7-publish/ REFRESHED with these verified finals — SHA-256 landscape c0bc155be76445d73087d39f95660c9fbef3e51048b2ff31c762e176eff30d2a, portrait 7bc4f0b2ae5c7b7a10c89bb11e4552a36f8d720d30a10dc5052c71c70987bf5e, identical to the Mac copies; the ep7-publish copies are NO LONGER stale. Episode remains NOT LAUNCHED — launch timing is the owner's call (weekly cadence).

**Caption timing fix — ASR-anchored timings (Nov 30, 2026, late).** Owner, watching the portrait final on mobile: "The baked subtitle seems a little late." Measured against faster-whisper (small, word timestamps) ASR of BOTH shipped finals (the embedded EN SRTs are byte-identical across orientations; offsets below are portrait, landscape within ASR jitter of the same values). BEFORE (cue start − speech onset, seconds, per sentence): beat 1 mostly ±0.25 (s2 −0.86); beat 2 s3 −1.08/−1.10; beat 3 −1.64…+1.12; beat 4 +1.26…+1.65 early then −0.94…−1.17; beat 5 +1.79…+4.04 late mid-beat; beat 6 −1.86…−2.08 early mid-beat. Cause: BOTH caption paths (burned .ass via panels.write_ass, SRTs via make_subtitles.py) used word share — cues sliced proportionally to word count over the full segment duration, assuming a uniform speaking rate. Two stacked errors: (1) the narrator's pace is far from uniform, and the error grows with beat length (beats 4–6 are 86–115 s) and with pacing variance, in both directions (late AND early); (2) the slice included the beat's TAIL_PAD silence (up to +0.70 s on beat 3), stretching every cue later within the beat. Not portrait-only and not a new-beats regression — the whole timing model.

Fix at the source: new make_timings.py ASRs each take (audio-umbrella/), aligns the DISPLAY script to the ASR word stream at character level (digit tokens expanded to spoken form on both sides — "709"→"seven oh nine", "12.92"→"twelve point nine two" — so ASR number formats wash out) and writes timings.json (per beat/sentence: fitted start/end + every DISPLAY word's onset). panels.py gains TAIL_PAD, sentence_windows() and chunk_bounds(): English chunks now start at their first word's measured onset; translated SRTs share their sentence's measured window by word/char weight (the audio is the English take in every track). Fallback without timings.json is word share over the SPEECH duration (segment − pad). build_umbrella.py now passes write_ass the speech duration. make_subtitles.py computes segment durations analytically (fitted take + TAIL_PAD) instead of probing out/seg — probing silently used a STALE 67.1 s seg4 from an intermediate rework build on the VM and corrupted beats 5–6 offsets in the first regeneration (caught before sync; analytic values match the shipped build to ≤5 ms, and a >0.1 s probe mismatch now prints a stale-segment warning). make_subtitles.py also regenerates the Studio SRT (EN + intro-card offset) so it cannot go stale. All 7 SRTs + Studio SRT regenerated (EN still 116 cues, texts unchanged), all 6 .ass regenerated.

AFTER (same measurement, regenerated SRT and .ass — identical numbers, shared timing source): every sampled sentence start within ±0.35 s in both orientations, the large majority within ±0.15 s; residuals are independent-ASR-pass jitter (two whisper passes of the same audio disagree by up to ~0.25 s on a word start). Two apparent outliers are measurement artifacts, verified: beat 3 s6 (−0.85) — the final's ASR mis-stamps "Essentially" ~0.85 s late; silencedetect pause structure of take vs final matches to 0.04 s and the cue sits at the take-measured onset. Beat 5 s3 landscape (+1.30) vs portrait (+0.24) on identical audio — landscape-pass jitter. Worst chunk-level case spot-checked in beat 5's old +4.0 region: chunks now −0.54…+0.28 (one −0.54 is the same cross-pass jitter; speech energy is continuous at the cue start). Portrait test segment built with the production filter chain + new beat5.ass: frames at 50.6 s / 56.3 s show exactly the cues whose onsets are 50.33 s / 56.02 s. Mac rebuild: make_clips NOT needed (no clip changes); clean_all + build_all ep13-sdr (clean mandatory — .ass content changed at identical segment durations, and build_umbrella skips duration-matched cached segments; the join re-embeds the regenerated SRTs). Episode remains NOT LAUNCHED; ~/workspace/ep7-publish/ still holds the pre-fix finals.

## Dec 1, 2026 — views correction: beats 5–6 re-recorded (owner's expert fix)

Owner, after the polish rebuild: "Views is actually how you handle this in most apis. Most gpu don't support sRGB image but they support a sRGB view allowing you to do conversion or not using a double view and the mutable flag. Compute shaders don't use views and therefore tend to bypass the color conversion entirely." The manuscript's SDR-tab section was corrected first (see files/doc-review/ep7-srgb-additions-draft-2026-11-30.md); the episode now matches it. Beats 5–6 re-recorded with Rueful Umbrella (old takes kept as audio-umbrella/beat5-pre-views.bak.mp3 / beat6-pre-views.bak.mp3; audio/ copies refreshed). ASR QC: char-level similarity 0.985 (beat 5) / 0.990 (beat 6) against the script, all new key phrases present, the deleted contrast phrases absent — sentence-exact in substance (residual is ASR tokenization noise).

**Beat 5 (14 → 17 sentences).** Kept verbatim: the why-formats-exist opening (sentences 1–6), the filtering passage (now 10–13), "Data textures are not colors." (now 15). Changed:
- DELETED: "Store a color texture in an sRGB format, and the moment the GPU samples it, the hardware decodes each texel back to linear light, before the value reaches your shader."
- NEW 7–9: "And in most APIs, sRGB is not really a property of the image itself." / "The image is created in a plain format, and its bytes are ordinary sRGB encoded values." / "The conversion lives in the view: sample through an sRGB view, and the hardware decodes each texel to linear light, before the value reaches your shader."
- Rule (was "color textures … get sRGB formats, decoded exactly once, on sampling") → "So the rule: color textures, albedo, diffuse maps, photos, are authored in sRGB and sampled through an sRGB view, decoded exactly once, on sampling."
- Data rule (was one sentence: "Normal maps, roughness, metalness, masks: tag one of those as sRGB, and the hardware will helpfully decode it, and corrupt your data.") → two sentences: "Normal maps, roughness, metalness, masks: those are sampled through plain views." / "Run one through an sRGB view, and the hardware will helpfully decode it, and corrupt your data."
- On screen: chips now labelled as views ("Vulkan view — VK_FORMAT_R8G8B8A8_SRGB" etc., one row, font ladder settles them inside the frame); rule panels → "COLOR textures → sRGB view / authored in sRGB, decoded once, on sampling" and "DATA textures → plain view / an sRGB view would corrupt the data". Checkerboard/kernel window re-timed to the new take's ASR (filtering sentences 73.609 → 94.457 s fitted = 0.571 → 0.733 of the segment incl. pad; was 0.545 → 0.770).

**Beat 6 (11 → 16 sentences).** Kept verbatim: the framebuffer opener, "Blending is where it matters most.", the blend-in-linear sentence, "Blend in encoded space instead…" (owner kept the "encoded" narration wording Nov 30), "The conversion costs nothing."
- DELETED: "Vulkan and Metal hand you an sRGB swapchain directly." and "Direct3D usually keeps the swapchain itself plain, and you render through an sRGB render-target view instead: the same encode on write, the same linear blending."
- NEW 2–4: "And here too, the view does the work." / "Most framebuffer and swapchain images are created in a plain format, in Vulkan, in Metal, in Direct3D alike, and rendered through an sRGB view." / "Where the image is created mutable, the same bytes can also carry a plain view: choose the sRGB view and the conversion is on, choose the plain view and it is off."
- Render sentence now opens "Render through the sRGB view, and every shading calculation stays in linear light; …" (was "Render into an sRGB framebuffer or swapchain, and …").
- Fragment sentence: "lands on an sRGB target" → "lands on the target" (rest unchanged). MSAA sentence: "on an sRGB target" → "on an sRGB view" (rest unchanged).
- NEW compute passage (11–14): "Compute is the gap in this system." / "A compute shader does not write through a view: it writes to a storage image, and storage image writes perform no sRGB conversion." / "So a compute pass that produces displayable color tends to bypass the hardware conversion entirely." / "It must either perform the sRGB encode itself, by hand, with the cost and the approximation risk from earlier, or hand its linear result to a later pass that writes through an sRGB view."
- Close: "And all of it is fixed-function hardware." → "Everything else is fixed-function hardware."
- On screen: the bottom-left panel's "Render targets / Vulkan: sRGB swapchain · Metal: sRGB drawable / Direct3D: sRGB render-target view" → "Swapchains & targets / created plain in every API — / rendered through an sRGB view"; pipeline heading "Every write to an sRGB target:" → "Every write through an sRGB view:" (steps and values unchanged: Stored sRGB 0.74 → Decode linear 0.51 → Blend in linear → Encode store sRGB 0.63); new footer line "Compute: no view → no conversion — encode by hand, or hand off to an sRGB view pass". The alpha-ramp blend panels are free-running loops (5 s cycle) and needed no re-timing.

**Durations / joins / subtitles.** New takes: beat 5 raw 118.248 s (fitted speech_end 128.000), beat 6 raw 113.568 s (fitted speech_end 122.761). Segments now 32.459 / 28.940 / 37.874 / 99.468 / 129.010 / 123.443 s; plain 451.191 s (finals with intro/outro ≈ 468.2 s on the owner's build). TAIL_PAD[5] re-derived for the new take: ASR-based estimate 0.330 measured 0.676 s of join air on the assembled test concat (below the band — the ASR word-end stamp runs ~0.28 s past the take's energy end on this take), so the pad was raised to 0.480 (mirrored in build_umbrella.py / panels.py / make_clips.py) and re-measured: joins 4→5 0.869 s, 5→6 0.819 s (silencedetect −40 dB on the stream-copy concat of the production-chain test segments — both in the 0.70–0.90 s band; joins 1→2, 2→3, 3→4 untouched). timings.json regenerated via make_timings.py for the new takes; all 7 SRTs + Studio SRT regenerated through the ASR-anchored pipeline (EN 137 cues, last end 451.191 plain / 461.191 studio); the 6 translated scripts' beats 5–6 rewritten to the new English with sentence counts aligned [7, 3, 6, 13, 17, 16] in every language (kept sentences reused verbatim). Chapters: only the last moves — sRGB Framebuffer Blending 5:23 → 5:37 (chapters.md + checklist updated). Verification frames in verify-views/ (landscape + portrait, both beats: view chips fit, settled checker 188/128 mid new window, alpha-peak fringe, pipeline values, compute footer, ASR-anchored captions landing on the new sentences). Mac rebuild (THE block for this cut, supersedes the timing-fix-only block): make_clips.py, then clean_all.py ep13-sdr + build_all.py ep13-sdr (clean mandatory — durations changed). Episode remains NOT LAUNCHED; ~/workspace/ep7-publish/ copies are stale (pre-views-correction) and must be refreshed from the Mac rebuild before any launch.

**Views rebuild VERIFIED — Dec 1, 2026, 04:45 EST scheduled check.** Owner's Mac rebuild (started 03:52 EST, "done" 04:32 EST; make_clips + clean_all + build_all ep13-sdr) landed: Mac finals in episodes/ep13-sdr/out/ modified 03:57:49 EST (landscape, 15,922,319 B) and 03:58:05 EST (portrait, 15,899,409 B). Both pulled to the VM and verified FULL PASS: durations 468.233 s landscape / 468.400 s portrait, 7 subtitle streams each. English track: 137 cues; contains "The conversion lives in the view" (00:04:31.454) and "Compute is the gap in this system" (00:07:02.486); zero "Vulkan and Metal hand you an sRGB swapchain", zero "OpenGL"; last cue ends 00:07:40.508 (the measured end of the final spoken sentence). Frames: beat 5 shows the three view chips ("Vulkan view — VK_FORMAT_R8G8B8A8_SRGB" / "Metal view — MTLPixelFormatRGBA8Unorm_sRGB" / "Direct3D view — DXGI_FORMAT_R8G8B8A8_UNORM_SRGB") and the checkerboard settled at 188 (linear) / 128 (gamma); beat 6 shows the "Swapchains & targets / created plain in every API — rendered through an sRGB view" panel, the "Blended in gamma space — too dark, with a fringe" label with the dark fringe visible, the pipeline heading "Every write through an sRGB view:" (0.74 → 0.51 → 0.63), and the footer "Compute: no view → no conversion — encode by hand, or hand off to an sRGB view pass". Burned-caption spot check (portrait, beat 5): the caption switches to "The conversion lives in the view…" between 271.55 s and 271.85 s; silencedetect (−40 dB) puts the speech energy onset at 271.777 s — the caption lands essentially on the onset, well within ±0.35 s. ~/workspace/ep7-publish/ REFRESHED with these verified finals — SHA-256 landscape ac55acabf7393ad8ee6ac00ad14aaef55623be02c2a9e36d43586114cc9b9b86, portrait d6307cee0d947151e8a957718830c8c3959c4bc1f122aca8d9fbd2d72bef0304, identical to the Mac copies; the ep7-publish copies are NO LONGER stale. One cosmetic observation for the owner's call: the beat-6 MSAA panel body still reads "Averages in linear too, on sRGB targets —" (narration says "on an sRGB view"). Episode remains NOT LAUNCHED.

**MSAA panel text fix (Dec 1, 2026, owner-approved).** The cosmetic leftover flagged in the verification entry above is fixed at the source: make_clips.py beat-6 bottom-right panel body, line 1 — "Averages in linear too, on sRGB targets —" → "Averages in linear too, on an sRGB view —" (now matches the beat-6 narration's MSAA sentence; the panel's second line "edges against bright backgrounds stay clean" is unchanged, and the swapchains panel title "Swapchains & targets" stays — it names the subject, its body already states the views framing). Full-source grep confirmed this was the only stale "target(s)" on-screen string in beats 5–6 (the remaining "target" hits are code comments/variables and the narration's own "lands on the target", which is settled spoken wording). New line measures 426 px against the panel's 486 px inner width — fits with room to spare. Beat-6 clip re-rendered via make_clips (3,706 frames, 123.533 s — duration identical to the previous clip, so no segment/subtitle/timing drift; panels.py and timings.json untouched). Verified from the rendered clip (verify-views/msaa-panel-fix-from-clip.png) and from a portrait-scale simulation (the portrait build scales this same frame to 720 wide — line legible, fully inside the panel; verify-views/msaa-panel-fix-portrait-crop.png). Mac rebuild: make_clips.py, then clean_all.py ep13-sdr + build_all.py ep13-sdr (clean mandatory — clip content changed at identical durations). Episode remains NOT LAUNCHED.

## Dec 1, 2026 — beat 3→4 "sound cuts" diagnosed at last: the gap was fine, its content wasn't (room-tone bed)

Owner flagged the 3→4 join a third time, on the verified Dec 1 finals: "the sound still cuts in the beat just before sRGB transfer function bit." The earlier fixes had measured the SILENCE GAP (0.89 s — the longest in the episode) and beat 3's last word (complete, with natural decay) and declared both fine. Both were true, and both missed it. Forensic pass on the shipped portrait final (envelope/RMS/sample-level analysis of all five joins, all six raw takes, and the fitted segments):

**What actually sounds cut — three stacked causes, and 3→4 is the worst join on every axis:**
1. **apad pads with exact digital zero; the episode's own pauses are never zero.** All 140+ within-beat pauses ≥0.30 s sit on the take's noise floor at −51…−57 dBFS RMS with literally 0.0% zero samples. At the joins the floor fell to absolute zero for part of the gap — the "room" switching off is the cut the ear hears, however long the gap is. Exact-zero share of each join gap (before): 1→2 27%, 2→3 22%, **3→4 67%**, 4→5 32%, 5→6 41%.
2. **Beat 3's raw take is truncated.** The file ends 0.14 s after its last word crosses −50 dB; only 0.055 s of file remains after the −60 dB crossing (every other take: 0.29–0.38 s), and its final 50 ms still sits at −65.7 dBFS vs −76…−79 dBFS for every other take — the tail never settles to the take's own floor. So at 3→4 the natural floor dies ~0.1 s after the last word and the exact-zero run stretches ~0.60 s (other joins: 0.17–0.34 s). Padding after a truncated tail (the Nov 28 TAIL_PAD fix) could never repair this — it only added more of the dead air that causes the percept.
3. **Beat 4's entrance is the loudest in the episode** (fitted first-word 100 ms bins −9 dB vs −10…−16 at the other joins) — full-level speech slamming in out of dead silence.

Concat mechanics exonerated: the actual gap in the final is 0.890 s ≈ nominal, and the max sample step at the boundary is 0.0000 — no timestamp jump, overlap, or click.

**Fix (build_umbrella.py only; durations, TAIL_PAD values, captions, timings and narration all untouched):** a room-tone bed is mixed under every segment — pink noise, low-passed at 9 kHz, gained to the beat's own fitted floor (probed per beat through the fitted chain over the take's head floor; episode-typical −54 dBFS), silent until 0.25 s before the fitted take ends, fading in under the decaying tail, then continuing at floor level through the whole pad. The next segment's own head floor takes over at the boundary, so the floor is continuous across every join, and a join now reads as a long natural pause (within-beat pauses in this episode run up to 1.16 s on the same floor).

**After (VM production-chain rebuild — build_umbrella.py + join_umbrella.py — same measurements on the new portrait final):** every join gap is now 100% nonzero, longest exact-zero run 0.000 s at all five joins; 3→4 gap RMS −60.7 → −55.5 dBFS (within-beat pauses: −51…−57); gap length unchanged at 0.890 s; beat 3's tail bins now settle −36 → −51 → −57 → −58 → −56 → −57 and hold the floor to the segment end, instead of dropping to −180 (dead) for the last ~0.6 s. Final duration 468.37 s (was 468.40 — container slop); integrated loudness −15.95 vs −15.93 LUFS. Mac rebuild: this fix rides the SAME combined block as the MSAA panel-text fix (make_clips + clean_all + build_all ep13-sdr — clean mandatory, segment audio content changed at identical durations). Episode remains NOT LAUNCHED.

**MSAA + room-tone rebuild VERIFIED — Dec 1, 2026.** Owner ran the combined block (make_clips + clean_all + build_all ep13-sdr; reported 08:13 EST). Mac finals in episodes/ep13-sdr/out/: landscape modified 12:57:14 UTC (15,985,049 B), portrait 12:57:30 UTC (15,929,714 B) — both pulled to the VM and verified FULL PASS. Durations 468.233 s landscape / 468.400 s portrait; 7 subtitle streams each; English track unchanged (137 cues, "The conversion lives in the view" and "Compute is the gap in this system" present, zero "OpenGL"); integrated loudness −15.9 LUFS. MSAA fix confirmed in the built landscape final (frame at 413 s, inside the 410.5–416.0 s MSAA sentence window): the panel reads "Averages in linear too, on an sRGB view — edges against bright backgrounds stay clean", alongside the "Swapchains & targets / created plain in every API — rendered through an sRGB view" panel, the pipeline values 0.74 → 0.51 → 0.63, and the compute footer. Room-tone fix measured on the portrait final (10 ms RMS bins, −40 dBFS speech threshold; AAC-decoded PCM): at 3→4 (speech end 108.520 s → start 109.500 s) the exact-zero share of the gap fell 67% → 5.7% (the residual is scattered single zero samples in the lossy-decoded noise bed — the longest exact-zero run collapsed 0.597 s → 0.019 s, vs 0.000 s on the pre-AAC test chain) and gap RMS rose −60.7 → −55.6 dBFS, in line with the episode's own pauses; spot check 5→6 shows the same profile (zero run 0.023 s, gap RMS −54.5 dBFS), as do all five joins now (gap RMS −54.5…−58.7 dBFS, longest zero run ≤ 0.029 s). ~/workspace/ep7-publish/ REFRESHED with these verified finals — SHA-256 landscape 4f57084698d86253f86d3320788b9782ab3a0e0ab787953dba348fe485e8d9c3, portrait 517b617bb08810b1547f53ef0399cd629d50c4f9eb3e4c5b14234b86be5586bf, sizes identical to the Mac copies. Episode remains NOT LAUNCHED.

## Dec 1, 2026 — SPLIT: beats 5–6 moved to the new Episode 8 (ep18-srgb-hardware)

Owner decision (Dec 1, 2026, after previewing the 7:48 six-beat cut): "These were supposed to be 3 min videos" — beats 5–6 (sRGB Texture Sampling + sRGB Framebuffer Blending, the Vulkan/Metal/Direct3D graphics-API material, ~4:12) became a NEW Episode 8, "What is sRGB Hardware Acceleration?", in the new folder episodes/ep18-srgb-hardware/ (the 18th production folder; display number 8). This episode is back to 4 beats: segments 32.459 / 28.940 / 37.874 / 99.468 s, plain 198.738 s (finals with intro/outro ≈ 215.8 s). The old Episodes 8–17 renumbered to 9–18 (folder slugs unchanged); card hues follow the new numbers in build-tools/make_intro_cards.py (this episode unmoved: hue(7) = 105.0°, cards unchanged).

What moved: the beats 5–6 narration takes (now ep18's audio-umbrella/beat1–2), their clips and the panels/clips code for them, and beats 5–6 of all six translated scripts. What stayed and was regenerated here: script.md (4 beats), timings.json (ASR-anchored, 4 beats), all 7 SRTs + Studio SRT (EN 59 cues, last end 197.747 s plain / 207.747 s studio), chapters.md (last chapter now 1:49 sRGB Transfer Function). build_umbrella.py / panels.py / make_clips.py / make_subtitles.py / make_timings.py trimmed to 4 beats (TAIL_PAD now {1: 0.320, 2: 0.240, 3: 0.700, 4: 0.390}; the room-tone bed code is unchanged and still pads every tail). The stale 6-beat finals in out/ and the copies in ~/workspace/ep7-publish/ are PRE-SPLIT — do not upload; refresh from the post-split Mac rebuild. Mac rebuild: clean_all.py ep13-sdr + build_all.py ep13-sdr (clean mandatory — beat count changed). Episode remains NOT LAUNCHED.

**Post-split VM verification — Dec 1, 2026.** Production chain run on the VM (build_umbrella.py + join_umbrella.py): plains 198.766 s landscape / 198.854 s portrait; finals with intro/outro 215.77 s / 215.87 s, 7 subtitle streams each; embedded EN track 59 cues, last cue ends 207.747 s (= Studio SRT). Joins (silencedetect −40 dB on the landscape plain): 1→2 0.758 s, 2→3 0.747 s, 3→4 0.856 s — all in the 0.70–0.90 s band, on the room-tone bed. Frame spot-checks: beat-4 transfer-function diagram (piecewise formulas, join point 0.04045, toe 0.0031308) and the green 105° title-first portrait intro card both render as designed. Mac rebuild (clean + build, above) still owns the deliverable finals.

## Dec 2, 2026 — LAUNCHED

Episode 7 launched Dec 2, 2026 (~16:48–17:00 EST) — the series is now 7 of 18 launched. YouTube: https://youtu.be/Vji9DSTaQbc — Public, custom thumbnail applied (publishing/assets/ep7-youtube-thumbnail.png), added to the series playlist PLWO5bX6m1JgA. Facebook Reel: https://www.facebook.com/reel/4770764346486503 — portrait intro-card cover applied. Chain edits done: Ep6's YouTube description gained "▶ Next episode: What is SDR? — https://youtu.be/Vji9DSTaQbc"; Ep6's Reel caption gained the final line "Episode 7 — What is SDR? — is out now: https://www.facebook.com/reel/4770764346486503". The Facebook TOC post was patched to the corrected 18-episode list with Ep7's Reel link in place of "coming soon" (Ep8–Ep18 remain "coming soon"). Upload copies were the refreshed post-split finals in ~/workspace/ep7-publish/ (215.800 s landscape / 215.900 s portrait, 7 subtitle streams), fetched from the owner's post-split Mac rebuild on Dec 2, 2026. Remaining circuit: profile share, Shorts, TikTok (deferred to the new account after Dec 28, 2026), Instagram/Threads (pending the show-account decision), LinkedIn (in sync with weekly releases after the Ep1–Ep6 catch-up).

## Dec 2, 2026 — subtitles published; playlist order verified

All 8 manual subtitle tracks for this episode are now published in YouTube Studio (verified Dec 2, 2026, ~17:38 EST): English (Studio SRT) + French, Spanish, Italian, Portuguese (BR), Chinese (Simplified), Punjabi, Hindi — all on the intro-offset Studio timing. The Hindi track was newly created for Ep7 (script.hi.md + subtitles/ep13-sdr.hi.srt in this folder). Automatic tracks were left untouched. Dubs are still NOT recorded for Ep7 — that remains the open translation item for this episode.

The series playlist PLWO5bX6m1JgA was switched to manual order and verified Ep1 → Ep7 on the public page (Dec 2, 2026); Play all starts at Ep1. Note: the playlist still contains a hidden "[Deleted video]" entry (the deleted first Ep5 upload) — invisible publicly, removal is the owner's call.


---

Dec 2, 2026 (Portuguese split into two tracks — owner decision): Portuguese is now TWO separate subtitle/script tracks, pt-BR and pt-PT. Audit of this episode's existing Portuguese: EUROPEAN, not Brazilian as previously recorded in this manifest and the checklist (evidence: "ecrã", "função por troços", enclisis throughout). The existing files were renamed script.pt-pt.md and subtitles/ep13-sdr.pt-pt.srt; a new Brazilian variant was created by register adaptation (sentence segmentation and cue timestamps preserved exactly): script.pt-br.md and subtitles/ep13-sdr.pt-br.srt (49 cues), plus the Studio-timing file ~/workspace/ep7-publish/subtitles-studio/sdr.pt-br.studio.srt staged for upload as "Portuguese (Brazil)". The Studio file of the existing track was renamed sdr.pt-pt.studio.srt. CONSEQUENCE: the Portuguese track published in YouTube Studio on Dec 2, 2026 and recorded above as "Portuguese (BR)" is European text — if it was uploaded under the Brazil label, the Studio-side fix (delete + re-add under the correct labels using the two staged files) is pending a browser session. Pipeline updated: make_subtitles.py now carries PT_BR + PT_PT (verified by a test regeneration — all other languages byte-identical), and join_umbrella.py embeds 8 mov_text streams in future builds.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 6 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
