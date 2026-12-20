# Episode 21 — What is H.273 / CICP? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py →
make_portrait_clips.py → build_umbrella.py → make_subtitles.py →
join_umbrella.py) to rebuild everything into `out/`.

Displayed as **Episode 21**. NEW episode (owner decision, Dec 8,
2026): H.273 / CICP moved up from the reserved Episode 29 slot to
Episode 21, immediately after Episode 20 (swapchain — "a label, not
a conversion"), whose thesis this episode generalizes from the live
display path to files and streams. Series is 30 episodes. Card hue
follows the DISPLAY number: hue(21) = 230.2° (golden-angle table in
build-tools/make_intro_cards.py).

## SOURCE note
Narration is the owner-approved script in `script.md` (4 beats:
1 The Labeling Problem · 2 Three Numbers · 3 Where the Numbers
Ride · 4 When the Label Is Wrong; 14/8/8/12 sentences), used
VERBATIM — panels.py carries NARR (TTS form) + DISPLAY (caption
form) derived from it by the _display replacement chain. Source
material: Ep10's held beat 6
(episodes/ep10-bt-standards/held-beat6-h273.md). Facts verified
Dec 8, 2026 against the H.273 / ISO/IEC 23091-2 tables: primaries
1 = BT.709, 9 = BT.2020, 12 = Display P3; transfer 13 = sRGB,
16 = SMPTE ST 2084 (PQ), 18 = ARIB STD-B67 (HLG); matrix
0 = identity (RGB), 1 = BT.709, 9 = BT.2020 non-constant
luminance; 2 = unspecified in all three tables. Combos:
sRGB = 1-13-0, HDR10 (BT.2100 PQ) = 9-16-9, HLG = 9-18-9.
Carriers: H.264/H.265 VUI, MP4 colr box (nclx), AV1
color_config, PNG cICP chunk; video_full_range_flag rides
alongside the three numbers. Front-running check passed: every
topic named is covered by Episodes 1–20.

## Inputs
- `script.md` + `script.<lang>.md` (fr/es/it/pt-br/pt-pt/zh/pa) —
  final owner-side texts. make_subtitles.py READS the translated
  scripts (sentence-aligned 1:1, asserted at generation) and never
  rewrites them.
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 8, 2026 via
  build-tools/umbrella_record.py. Raw durations 58.08 / 54.44 /
  48.08 / 43.84 s; fitted (atempo 0.92) 63.13 / 59.17 / 52.26 /
  47.65 s. ASR QC (faster-whisper small): full-take transcripts
  match the script sentence-for-sentence with no repeats or false
  starts; raw word-level similarity 0.953 / 0.726 / 0.850 / 0.877
  is depressed only by Whisper collapsing the spelled-out tokens
  ("B T seven oh nine" → "BT709", "H dot two seven three" →
  "H.273") — the takes themselves are verbatim-clean.
- `clips/beatN.mp4` + `clips/portrait/beatN.mp4` — programmatic
  clips (make_clips.py / make_portrait_clips.py, PIL + numpy +
  stdlib only, 30 fps true unique frames, full segment length):
  beat 1 — a file box filled with a grid of bare numbers, three
  empty label slots (Primaries / Transfer / Matrix) with question
  marks, the rendered picture beside the box shifting wrong (red
  off, brightness off) on the closing lines; beat 2 — three
  columns (Primaries / Transfer / Matrix) whose rows land as
  spoken (1 → BT.709, 9 → BT.2020, 12 → Display P3; 13 → sRGB,
  16 → PQ, 18 → HLG; 1 → BT.709, 9 → BT.2020, 0 → RGB), closing
  with two tag cards building digit by digit ("9 · 16 · 9 =
  HDR10", "1 · 13 · 0 = sRGB"); beat 3 — the tag "9 · 16 · 9"
  travelling into four carriers (H.264/H.265 VUI, MP4 colr box ·
  nclx, AV1 color configuration, PNG cICP chunk), the full /
  limited range flag beside it, and a closing "2 — UNSPECIFIED"
  stamp over an empty tag; beat 4 — the same picture read as
  9-16-9 (rich) and as BT.709 (flattening, washed, muted) under
  the same numbers, closing with the tag stamped onto the file.
  Portrait clips are native 720×1280 re-layouts of the same
  diagrams (portrait parity). All clip text is white / light grey
  (no orange text); colour is carried by diagram elements only.
- Standard-name chips (owner rule, Dec 5, 2026), timed from ASR
  word onsets in timings.json: beat 2 — "BT.709" and "BT.2020" on
  both spoken mentions each (sentence 3 words 7/10, sentence 5
  words 7/10), "ST 2084" on the spoken word "PQ" (sentence 4
  word 10); beat 4 — "BT.709" (sentence 2 word 13), "BT.2020"
  (sentence 3 word 2). Sequential chips at one anchor never
  overlap: each chip's window ends where the next begins
  (Context.md standard 18).
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache /tmp/ep21-h273-asr-cache).
- `subtitles/` — 8 SRTs + 8 Studio SRTs from make_subtitles.py
  (cue counts: en 61, fr 55, es 52, it 51, pt-br 50, pt-pt 51,
  zh 48, pa 50), all sentence-aligned 1:1 with the English
  (14/8/8/12 sentences per beat). NO Hindi track (Ep16–20
  precedent; Hindi is the owner's separate call). Translated
  DUBS were not recorded (separate later step, series-wide).
- Intro/outro cards at hue 230.2° via build-tools/make_intro_
  cards.py / make_outro_cards.py (generated Dec 8, 2026; title
  fits both orientations, frame-verified).
- TAIL_PAD = {1: 0.32, 2: 0.17, 3: 0.51} in panels.py,
  build_umbrella.py and the clip renderers — sized from the
  takes' measured fitted trailing tails (0.41 / 0.56 / 0.22 s,
  ASR speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes'
  own pause floor (pause-centre probe, as Ep20) — never bare
  digital silence. Build pattern is Ep20's build_umbrella.py
  (loudnorm + compressor chain, graph-trim/mux-headroom encode,
  decode-assembled plains) with ONE adaptation: the portrait
  pass takes its video from the native portrait clips instead
  of a blurred pad, audio from the finished landscape segment.

## Dec 8, 2026 — production + VM test-segment verification

Produced to BUILD-READY state: NO VM finals — the deliverable
finals come from the owner's Mac rebuild (below). The encode
chain was proven on the VM by running build_umbrella.py only
(segments + decode-assembled plains; join_umbrella.py was NOT
run, and the test outputs were removed afterwards, leaving
out/ empty):

- Segments (fitted take + TAIL_PAD): landscape 63.53 / 59.39 /
  52.82 / 47.72 s; portrait 63.47 / 59.34 / 52.77 / 47.67 s;
  test plains 223.27 s landscape / 223.27 s portrait (analytic
  timeline 223.21 s), each h264 + AAC stereo 48 kHz.
- Test plain loudness −16.00 LUFS integrated, TP −3.35 dBTP
  (target −16 ± 0.5).
- Subtitle embed proven on a /tmp copy of the test plain via
  join_umbrella.embed_subs: exactly 8 mov_text streams (eng
  default, spa, fra, ita, pan, por ×2, zho).
- Frame-verified: intro cards at hue 230.2° (title fits, both
  orientations), outro cards; beat 1 slots/numbers box/wrong-shift
  picture; beat 2 table (values 1/9/12, 13/16/18, 1/9/0), chips at
  their spoken words, closing tag cards; beat 3 carriers + range
  flag + UNSPECIFIED close; beat 4 correct/flat pair + stamped-tag
  close; portrait segments show the persistent beat banner (ink
  inside the safe margins), native diagrams and burned captions
  in the MarginV 330 zone, factually identical to landscape.
  Defects found in verification and fixed at the source before
  the final test build: beat-2 rows first landed one sentence
  late (anchor off-by-one) and their labels were centre-anchored
  onto the row arrows; beat-3 carrier sub-lines ran under the
  inner tags; beat-4's closing line overlapped its tag card and
  its testimony overlapped the digits (standard 18); portrait
  beat-2 group headers clipped at the left edge; two portrait
  annotation lines sat inside the caption band and were removed
  (the landscape lines stay).
- Chapters (from the fitted timeline): 0:10 The Labeling
  Problem / 1:13 Three Numbers / 2:13 Where the Numbers Ride /
  3:06 When the Label Is Wrong (chapters.md). Expected final
  length with intro card + outro + hold ≈ 240.3 s.
- NOT LAUNCHED — launch is the owner's call. The owner's Mac
  rebuild owns the deliverable finals:
  `python3 clean_all.py ep21-h273-cicp` then the PATH-prefixed
  `build_all.py ep21-h273-cicp`.

## Dec 9, 2026 — intro card title on one line (owner direction)

The intro card wrapped the title as "What is H.273" / "/ CICP?"
(landscape) and "What is H.273 /" / "CICP?" (portrait). Owner:
"Let's not split h273 and cicp on 2 lines." Fix in the shared
generator (build-tools/make_intro_cards.py): a ONE_LINE_TITLES set
(ep21-h273-cicp only) makes overlay_png size the title with
fit_wrap(max_lines=1) instead of the title-first fit_title policy —
landscape lands at 40 px in the 488 px column, portrait at ~50 px
centred, both verified on the regenerated cards' settled frames.
No other episode's card changes. Outro cards carry no episode
title — untouched. Publishing assets regenerated from the new
cards (ep21-youtube-thumbnail.png, ep21-reel-cover-introcard.png).
Rebuild ran on the owner's Mac Dec 9, 2026 (SUMMARY OK; finals
240.27 s; the one-line title confirmed in the final's own card
frame) and the episode was RE-STAGED Unlisted the same day:
https://youtu.be/Dk4OG-gGGK8 (full package verified — title/
description exact with Previous → Ep20 K0FyxOSgSv0, 15 tags, new
one-line thumbnail, end screen → series playlist, 8 subtitle
tracks with plain French/Spanish labels, NOT in playlist). The
Dec 8 staging f7TJLkQMzWY was deleted Dec 9, 2026 after the
replacement verified, and Ep22's staged description Previous line
was re-pointed to the new URL.


## Dec 14, 2026 — Cinematic plate rework, beats 1 and 4 (test segments only)

Per the owner's cinematic-footage-first ruling (Dec 14, 2026): the
flat cartoon landscape is gone from beats 1 and 4. The Ep20
suite/display plates are copied into this episode's clips/ as
plate-opening.mp4 and plate-stream.mp4 and carry both beats, read
through a PlateReader (ffmpeg rawvideo pipe, PIL + numpy + stdlib
only — the Ep20 pattern). make_clips.py (landscape) and
make_portrait_clips.py (native portrait, plates as a 720x405 band)
changed; beats 2-3 are byte-identical to before in both files
(verified).

Beat 1: the opening plate is slowed (source = t x 10/A[4]) under the
three empty label slots; the stream plate then plays the dissolve,
flight and re-form, its snapped final second ping-ponging for the
settled tail. Overlays on the existing cues: the slots (fading as the
callback lands), "The display was told live — at the swapchain" /
"Files cannot negotiate", "H.273 — CICP" / "A dictionary of numbers"
over the bottom gradient band (the settled display fills the upper
frame with bright sky, so the title rides the band), and at "guess
wrong" the plate itself is graded wrong programmatically (red off,
brightness off, muted — the wrong_arr treatment over footage).
Beat 4 follows the script's close: the stream plate re-forms FLAT
and is held in its pre-snap window (source 7.35-8.15 s, ping-ponged)
under "Read as BT.709" / "Flat, washed out, muted" — the picture is
never read right until the tag lands at A[10], when the plate plays
through its snap and the correct rendering returns under the
"9 · 16 · 9" stamp. The BT.709 / BT.2020 name chips are unchanged.

Clips re-rendered on the VM — landscape: beat1.mp4 63.53 s /
7,376,649 B (was 463,341 B), beat4.mp4 47.73 s / 12,687,061 B (was
372,159 B); portrait: beat1.mp4 63.53 s / 2,710,732 B, beat4.mp4
47.73 s / 4,729,870 B — all clip durations unchanged. Full-episode
test segments in ~/workspace/ep21-h273-cicp-testCINE/: landscape
plain 223.267 s / 52,078,975 B, portrait plain 223.267 s /
23,538,663 B (plains exclude the ~17.0 s title/sting wrapper;
223.267 + 17.003 = 240.27 s, the episode's exact total).
Frame-verified from the built segments, both orientations: slots +
travelling picture, callback, dictionary title, wrong-grade shift,
flat hold, closing snap + tag, and beats 2-3 diagrams untouched.
Caveat: beat 4's closing holds the plate's final frame under the tag
for the last ~4 s (the settled frames are near-static, so it reads
as a held correct picture). NOT in the staged cut — the Mac rebuild
owns the finals; verdict pending the owner's review of the test
segments.

## Dec 19, 2026 — Renumbered: Episode 21 → Episode 29, plus the BT.601/709 splice

Owner decision Dec 19, 2026: this episode moved from Episode 21
back to Episode 29, immediately before the rainbow finale (the
Dec 8, 2026 move into the HDR block is reversed — the episode is
codec-specific and belongs after a codecs episode; Vulkan's
swapchain spaces enumerate whole colour spaces and never carry
the three-number triple, so the Ep20 pairing was semantic only).
Folder renamed ep21-h273-cicp → ep29-h273-cicp (two-phase
rename); in-folder slug references updated throughout. Intro and
outro cards regenerated at the new number's golden-angle hue,
250.2° (was 230.2° at Episode 21); the one-line title rule in
make_intro_cards.py (ONE_LINE_TITLES) moved with the slug.

Folded into the same rebuild, the beat-4 default line was
corrected on the owner's flag (he remembered Rec.601; the audit
confirmed the convention is resolution-based and H.273 itself
defines no default). Old line: "A player handed no label does
what players have always done: it assumes BT.709." New line: "A
player handed no label does what players have always done: it
guesses by size — BT.601 for standard definition, BT.709 for high
definition." Single-sentence splice, Rueful Umbrella: the new
sentence recorded with /opt/hatch/bin/tts, located the old
sentence by ASR at 3.82–9.72 s of the take, speech-RMS gain
1.005, 5 ms crossfades; take 43.840 s → 49.610 s. Pre-fix take
kept as audio-umbrella/beat4-pre-default-fix.bak.mp3. Timings
regenerated (beats 1–3 sentence starts identical to before);
beat-4 clips re-rendered both orientations with the new
BT.601 chip ("BT.601 — The SD Standard", gold, at the spoken
word, handing off to the BT.709 chip); script.md and all seven
translated scripts updated (sentence counts preserved); the
line also updated in panels.py NARR/DISPLAY. ASR QC of the
spliced take transcribes exactly as scripted.

Rebuilt on the VM the same day (owner away from his Mac; VM
builds authorized for now): landscape 246.543 s, portrait
246.543 s (was 240.27/240.30; +6.27 s is the splice delta);
8 subtitle tracks (pt-BR/pt-PT split). Earlier entries in this
manifest keep the old number/slug as written at the time.
Cross-reference note: beat 1's "The last episode showed the
display being told, live, at the swapchain" now follows Paint
(Ep28), not Ep20 — flagged to the owner in the renumber report;
not rewritten.

## Dec 20, 2026 — Beat-1 swapchain reference splice (owner's choice)

The one break left by the Dec 19 renumber is fixed. Beat 1's
opening callback no longer calls the swapchain episode "the last
episode" (at Ep29 the predecessor is Ep28 Paint). Old line: "The
last episode showed the display being told, live, at the
swapchain." New line: "The swapchain episode showed the display
being told, live, at the swapchain." The owner picked this splice
Dec 20, 2026 over leaving the line as-is.

Single-sentence splice, Rueful Umbrella, same workflow as the
beat-4 fix: the new sentence was recorded with /opt/hatch/bin/tts;
ASR located the old sentence at 23.62–28.24 s of the beat-1 take;
speech-RMS gain 0.835 (−1.56 dB); 5 ms crossfades; surrounding
pauses preserved. Take 58.080 s → 58.790 s. Pre-fix take kept as
audio-umbrella/beat1-pre-swapchain-ref-fix.bak.mp3. ASR QC of the
spliced take transcribes the new sentence exactly as scripted;
the neighbouring sentences ("…which curve, which matrix." /
"Files cannot negotiate.") are intact.

Text updated at source: script.md (NARR and DISPLAY), panels.py
NARR/DISPLAY, and all seven translated scripts (fr/es/it/pt-br/
pt-pt/zh/pa — the changed sentence's opening phrase re-pointed
from "previous episode" to the swapchain episode in each;
sentence counts preserved in every language). Timings
regenerated: beat-1 sentences 1–7 starts unchanged within ASR
jitter (sentence 7 at 25.652 s, was 25.674), sentences 8–14
shifted by the splice delta; beats 2–4 timings identical.
Beat-1 clips re-rendered in both orientations (64.30 s;
landscape 7,493,504 B, portrait 2,743,681 B) and frame-verified:
label slots, callback overlay, dictionary title, wrong-grade
shift and closing line all readable, correct capitalization, no
overlaps, in both orientations.

Rebuilt on the VM (clean → build, one plain cut per orientation
before the join): landscape 247.333 s, portrait 247.333 s (was
246.543 s both; +0.79 s is the splice delta). Join self-check
passed; audio/video skew 0.02 s. Exactly 8 embedded subtitle
tracks in each final. Cue counts: en 62 · fr 56 · es 53 · it 53 ·
pt-br 51 · pt-pt 52 · zh 49 · pa 50. Subtitle content checked,
not just presence: the first cue in every language is the
episode's true opening line, and the beat-1 cue at 0:25.7 carries
the new sentence in all eight languages (verified again in the
final's embedded English track at 0:35.7). Chapters updated for
the shift: beat 2 at 1:14, beat 3 at 2:14 (beat 4 unchanged at
3:06). New finals collected into files/out/ under the
ep29-h273-cicp names (landscape 26,432,676 B; portrait
14,199,648 B; MD5-identical to the episode out/ copies).

Positional audit after the fix: no remaining "last episode" /
"previous episode" reference to the swapchain anywhere in the
episode's script, panels, translated scripts, or subtitles.
Beat 4's "They convert nothing — the swapchain lesson, one level
down" is a topic callback and is untouched, as is the beat-1
on-screen overlay "The display was told live — at the swapchain"
(it never carried the positional wording). Nothing staged,
uploaded, or published; the staged Unlisted upload still carries
the pre-splice cut and is replaced at the pending re-stage.

## Dec 20, 2026 — Beat-1 splice, sections-refactor finding A3

Done in the same pass as findings A1/A2/A4, ahead of the codec block
(Episodes 24–32) being inserted before this episode: once those episodes
exist, "every episode so far" is no longer only about meaning. Old line:
"Every episode so far has been about meaning." New line: "Every color
episode so far has been about meaning." Single-sentence splice, Rueful
Umbrella, same workflow as this episode's Dec 19/20 fixes: the new
sentence was recorded with /opt/hatch/bin/tts
(avocado_v2:vd2_somber_umbrella); ASR (faster-whisper small) located the
old sentence at 0.00–2.60 s of the beat-1 take; speech-RMS gain 1.141
(+1.15 dB); 5 ms crossfades; the pause before "Primaries say…" is
preserved. Take 58.790 s → 60.070 s. Pre-fix take kept as
audio-umbrella/beat1-pre-sections-splice.bak.mp3. ASR QC of the spliced
take transcribes the new sentence exactly as scripted; the rest of the
beat (including the Dec 20 swapchain line) is intact. Text updated at
source: script.md (NARR and DISPLAY occurrences), panels.py NARR
(DISPLAY derives from it), and all seven translated scripts
(fr/es/it/pt-br/pt-pt/zh/pa — the "color episode" qualifier added in
each; sentence counts preserved). chapters.md carries beat titles only
and does not quote the sentence — unchanged. Timings regenerated with
make_timings.py: beat-1 sentence starts shifted by the splice delta
(sentence 2 at 4.739 s, was 3.478), beats 2–4 timings identical.
Translated AUDIO was not touched (the standing precedent from this
episode's earlier splices: only the English master take is re-voiced;
translated scripts are text-only, and translated dubs are a separate
later step). Generated subtitles/*.srt still carry the old wording
until the coordinator's rebuild. Rebuild (clean + build) is the
coordinator's step, not done here.
