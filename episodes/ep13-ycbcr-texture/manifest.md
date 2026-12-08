# Episode 11 — What is Y′CbCr Texture? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py`, then `python3 build_umbrella.py`, then
`python3 make_subtitles.py`, then `python3 join_umbrella.py` here to
rebuild everything into `out/`.

Displayed as **Episode 11**. The folder is still ep12-ycbcr-texture:
the episode was produced Dec 3, 2026 as Episode 10, and the owner's
renumbering later the same day (BT Standards → Episode 9, YCbCr →
Episode 10, this episode → Episode 11) renamed it; the folder rename
to ep12-ycbcr-texture rides the single rename pass. Card hue follows
the DISPLAY number: hue(11) = 295.1° (golden-angle table in
build-tools/make_intro_cards.py; the cards were first generated at
157.6° and regenerated at 295.1° the same day).

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep10-script-draft-2026-12-03.md, "sound good
overall"), used verbatim except beat 1's two unspaced "RGB", spaced
to "R G B" per the series TTS letter-pronunciation convention
(captions display "RGB" via panels.DISPLAY). Four beats: 1 Not just
a texture · 2 The conversion object · 3 The catch: immutable
samplers · 4 The other catch: no sRGB decode (656 words). The
episode focuses on the Vulkan object, per the owner's direction;
Metal/Direct3D get a brief contrast at the end of beat 4. The
matching book section (manuscript Y'CbCr tab) was NOT touched in
this pass — its draft lives in files/doc-review/.

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 3, 2026 via
  build-tools/umbrella_record.py. Raw durations 55.20 / 76.76 /
  62.88 / 78.76 s (138–153 wpm — no dragged or false-start takes);
  fitted (atempo 0.92) 60.00 / 83.43 / 68.35 / 85.61 s.
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length): beat 1 — a decoder/camera frame splits into planes and
  the sampler gathers/reconstructs/converts them into one RGB
  texture; beat 2 — the VkSamplerYcbcrConversion panel assembling
  row by row (format, ycbcrModel, ycbcrRange, components, chroma
  offsets, chromaFilter, forceExplicitReconstruction) beside a live
  decode preview that is encoded once (709, narrow) and decoded
  with the highlighted matrix, so the 601/2020 decodes visibly
  shift; beat 3 — the conversion chained into BOTH the sampler and
  the image view creation (one link removed → INVALID), then the
  sampler locked into a descriptor set layout as an immutable
  sampler (swap attempt bounces; a second mode is a second
  layout); beat 4 — the sampled RGB stops at a "no sRGB decode
  here" gap before a linear-rendering block, bridged by a
  hand-written shader block (transfer curve straightening), with
  the Metal and Direct3D contrast cards below. On-screen enum
  names are the real Vulkan spellings (VK_FORMAT_G8_B8R8_2PLANE_
  420_UNORM, VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_601/709/2020,
  VK_SAMPLER_YCBCR_RANGE_ITU_FULL/NARROW, VK_CHROMA_LOCATION_
  COSITED_EVEN/MIDPOINT, VK_FILTER_NEAREST/LINEAR) — the script
  draft's approximate "…_BT_601" form was NOT used.
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets). One patch vs the stock file:
  _expand_number handles "2020" (["twenty", "twenty"]) — the
  inherited code crashed on it.
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 87, fr 78, es 71, it 75, pt-br 72, pt-pt 73,
  zh 62, pa 66), all sentence-aligned 1:1 with the English
  (9/11/15/11 sentences per beat). Translated scripts
  script.<lang>.md exist for fr/es/it/pt-br/pt-pt/zh/pa
  (machine-draft header). NO Hindi track: Episode 8, the model
  episode for this production, carries none (Hindi narration
  scripts exist for Episodes 1–6 only) — flagged to the owner;
  a Hindi track can be added the same way if wanted. Translated
  DUBS were not recorded (separate later step, series-wide).
- Intro/outro cards at hue 295.1° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free cover-art-video.png;
  portrait card title-first, block ends y=897).
- TAIL_PAD = {1: 0.45, 2: 0.50, 3: 0.55} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.28 / 0.23 / 0.18 s, per-frame
  RMS scan) for ~0.73 s of join air; segment tails are padded with
  the room-tone bed at the takes' own pause floor (pause-centre
  probe, as Ep8) — never bare digital silence.

## Dec 3, 2026 — production + VM verification

Full chain run on the VM (make_clips → build_umbrella →
make_subtitles → join_umbrella): segments 60.467 / 83.935 /
68.900 / 85.609 s; plains 298.932 s landscape / 298.988 s
portrait; finals with intro/outro 315.985 s landscape /
316.033 s portrait, each h264 + AAC stereo 48 kHz + exactly 8
mov_text subtitle streams (EN first/default). Loudness −15.89 /
−15.90 LUFS integrated. Joins in the landscape plain
(silencedetect −40 dB): 1→2 gap 0.747 s; all three joins measure
0.00% exact-zero samples with longest zero run 0.000 s — the
room-tone bed carries every join, no dead air. Portrait header
ink measured inside the x 72..648 safe zone (beats 3/4: 76..641
and 79..639; build_umbrella.make_header now shrink-to-fits).
Frame-verified in the finals: beat 1 planes/sampler flow with
persistent portrait banner and burned captions, beat 2 panel
(model highlight and preview matrix label in sync: BT.601 at the
601 highlight), beat 3 chains + layout lock, beat 4 bridge +
straightened transfer curve + contrast cards. Chapters:
0:10 Not just a texture / 1:10 The conversion object /
2:34 The catch: immutable samplers / 3:43 The other catch:
no sRGB decode (chapters.md). NOT LAUNCHED — launch is the
owner's call (weekly cadence; the publishing checklist instance
is a separate step). The owner's Mac rebuild owns the
deliverable finals: `python3 clean_all.py ep12-ycbcr-texture`
then the PATH-prefixed `build_all.py ep12-ycbcr-texture`
(folder slug until the rename pass).

## Dec 5, 2026 — staged UNLISTED on YouTube

Staged UNLISTED Dec 5, 2026 (~19:29 EST):
https://youtu.be/4804e7HVsd8 — publish pending the owner's go.
Full package verified at staging: title and description
verbatim (Previous → Episode 12, https://youtu.be/kPvasgKA9FY),
custom thumbnail (publishing/assets/ep13-youtube-thumbnail.png),
15 tags (core set + ycbcr texture, sampler ycbcr conversion,
vulkan, ycbcr conversion, multiplanar formats), category
Science & Technology, AI disclosure Yes, end screen → series
playlist, all 8 subtitle tracks published (EN + fr/es/it/pa/
pt-BR/pt-PT/zh — Portuguese SPLIT; no Hindi track, owner's
call still open). The upload copy is the owner's Mac landscape
final from his Dec 5, 2026 rebuild (clean + build, SUMMARY OK;
315.93 s landscape / 316.03 s portrait, 8 subtitle streams),
which carries the Dec 5, 2026 standard-name chips audit fixes
(beat-1 sRGB chip; beat-2 model emphasis retimed to the ASR
onsets). Feed launch stays Wed Jan 13, 2027.

## Dec 5, 2026 — PUBLISHED on YouTube

Published PUBLIC Dec 5, 2026 (~19:51 EST) on the owner's go:
https://youtu.be/4804e7HVsd8. Appended to playlist
PLWO5bX6m1JgA at END; public order verified Ep1 → Ep13 with
Ep13 last (13 videos). Ep12 chain done at the flip: Ep12's
description gained "▶ Next episode: What is Y′CbCr Texture? —
https://youtu.be/4804e7HVsd8" and Ep12's end screen re-pointed
from the series playlist to Ep13. Full package as staged (see
the staging entry above): title/description verbatim, custom
thumbnail, 15 tags, Science & Technology, AI disclosure Yes,
all 8 subtitle tracks live in the CC menu; full metadata
standard verified on the public page. Feed launch stays
Wed Jan 13, 2027.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 35 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
