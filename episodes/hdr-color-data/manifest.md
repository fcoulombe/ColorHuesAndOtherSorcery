# Episode 21 — What is HDR Color Data? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 21** — the NEW episode inserted immediately
before RGBM by the owner's Dec 20, 2026 decision (the uncompressed
HDR linear format — half float / RGBA16F / OpenEXR — had no episode
of its own; uncompressed HDR non-linear is already covered by the
PQ / HLG / HDR10 episodes). Card hue follows the DISPLAY number:
hue(21) = ((21−1)×137.508) mod 360 = 230.2° (golden-angle table in
build-tools/make_intro_cards.py). NOTE: the slug is NOT in the
shared generator's `_EPISODE_ORDER` yet — the cards in this folder
were rendered Dec 20, 2026 by calling `make_card` /
`make_outro_card` directly with hue=230.2 passed explicitly, so no
shared build-tool file was changed. The pending insertion renumber
(RGBM→22 … Rainbow→31) adds the slug to the table and re-cards the
shifted episodes; until then the `ep21-*` files in
`publishing/assets/` still belong to RGBM's staged package, so this
episode's thumbnail/cover frames live in THIS folder
(`ep21-youtube-thumbnail.png`, `ep21-reel-cover-introcard.png`,
settled intro-card frames) and move at the renumber.

STATUS (Dec 20, 2026): BUILT AND VERIFIED ON THE VM, finals
collected in files/out/. Built under the owner's Dec 20, 2026
production order ("Generate the episode"). Whether separate
OpenEXR / float-texture episodes follow is the owner's call after
he watches this one. Mac finals remain the canonical masters under
the standing workflow; the sync cron carries the production inputs.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026
(files/doc-review/ep21-halffloat-script-draft-2026-12-20.md), used
VERBATIM — verified word-for-word against panels.py (730 words,
4 beats: 1 The Wall at One · 2 Anatomy of a Half Float · 3 Where
Half Float Lives · 4 Eight Bytes a Pixel; 10/10/13/9 sentences).
The title "What is HDR Color Data?" is the owner's Dec 20, 2026
choice (the draft's working title was "What is Half Float?").
"H D R", "R G B A sixteen F", "Open E X R", "E X R", "sc R G B"
and "G P U(s)" are the TTS spellings in panels.py (NARR form); the
caption form (DISPLAY) shows HDR / RGBA16F / OpenEXR / EXR /
scRGB / GPU. Facts are anchored in source.md (IEEE 754 binary16;
OpenEXR Technical Introduction; SMPTE ST 2065-4).

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/ (recorded with
build-tools/umbrella_record.py, Dec 20, 2026). Raw takes
57.08 / 65.88 / 91.60 / 56.36 s; fitted at ATEMPO 0.92 →
62.04 / 71.61 / 99.57 / 61.26 s (≈147 wpm, in the neighbours'
range; ASR transcripts match the script — no dragged or
false-start takes). ASR speech ends 61.413 / 71.283 / 99.130 /
60.935 s → fitted trailing tails 0.63 / 0.33 / 0.44 s; TAIL_PAD
{1: 0.10, 2: 0.40, 3: 0.30} brings every join to ≈0.73 s of air,
bridged by the room-tone bed exactly as in the neighbours'
build_umbrella.py (bed probed from the takes' own pause floor).
Loudness: the series chain (compressor + measured loudnorm +
delivered-domain trim); the delivered finals measure −15.93 LUFS
(landscape) / −15.95 LUFS (portrait) integrated, true peak
−3.3 dBTP — at the −16 LUFS target, under the −1.5 dBTP ceiling.
make_timings.py carries ONE episode-local fix (Dec 20, 2026): the
inherited `_expand_number` crashed on the year 2003 (fell through
to `_int_words`, ONES[20] index error); a 2000–2099 branch ("two
thousand and three") was added in THIS episode's copy only.

## VISUALS (Dec 14, 2026 cinematic-first standard)
Four generated cinematic plates (1280×720, 24 fps, 10.000 s each,
no people, no readable text, no logos), frame-verified at
start/middle/end before wiring and again in the built finals:
- clips/plate-canyon.mp4 — desert slot canyon, blazing sun disc,
  near-black shadow (video 97895a50-be09-53c0-9d68-9192381c2d8e);
  beat 1 opening and closing.
- clips/plate-suite.mp4 — dark grading suite, monitor with a
  vivid HDR neon-city render, control surface (video
  988c1f40-b2b3-52a4-b20e-b2e1c7a14fe8); beat 3 GPU phase.
- clips/plate-stage.mp4 — dark film stage, cinema camera on a
  dolly, soft key light through haze (video
  2830654c-ebf7-503f-bdcc-c30c7f99a49f); beat 3 OpenEXR phase.
- clips/plate-gpu.mp4 — extreme macro of a GPU board, memory
  chips, gold traces, blue light sweep (video
  7219b5d6-9f34-550b-b94b-02d2540efd51); beat 4 under the cost
  overlays.
Plates ping-pong (no loop join). Programmatic overlays carry the
information: beat 1's clip wall (values 6.0 / 24.0 / 1,000 → flat
1.0), shadow step strip, integer combs; beat 2's bit anatomy
(1 sign / 5 exponent / 10 mantissa building group by group, FP32
row, range ruler to 65,504, 1,024-step doubling zoom, growing
steps, shadow/highlight panels) — genuinely diagrammatic, drawn;
beat 3's RGBE shape card (shape only — the mechanism is RGBM's
own episode; no front-running); beat 4's byte bars (4 vs 8 bytes,
≈66 MB 4K frame) and hardware-history stamps. Format chips land
on the spoken word via timings.json word onsets: RGBA16F,
scRGB, OpenEXR, ACES. All on-screen text Title Case / sentence
case per the Dec 7, 2026 standard; no orange text in-episode;
portrait headers persist per beat, burned captions at MarginV
330, content band clear of the caption zone (verified in the
built portrait segments).

## BUILD record (VM, Dec 20, 2026)
Plain cuts: landscape 295.317 s, portrait 295.352 s. Finals
(with intro/outro): **landscape 312.33 s** (video 312.33 / audio
312.33, join self-check OK), **portrait 312.37 s** (video 312.37 /
audio 312.38, OK) — A/V skew ≤ 0.30 s in both. Exactly one plain
cut per orientation stood in out/ before the join.
Subtitles: 8 embedded mov_text tracks in EACH final (order:
English, Spanish, French, Italian, Punjabi, Portuguese (Brazil),
Portuguese (Portugal), Chinese — the Ep20–22 pattern; Portuguese
split, no Hindi). Cue counts en 88 · es 82 · fr 83 · it 78 ·
pa 76 · pt-br 79 · pt-pt 81 · zh 62, identical in both finals.
First cue of every track verified = beat 1's opening line in
that language; cues cover all four beats (last cue ends at the
plain-cut end, 4:55.278). Audio energy: silencedetect (−50 dB,
≥1.2 s) finds NO silent stretch inside the narration — the only
one is the silent outro card (305.3–312.3 s), as designed;
join pauses carry the room-tone bed (no digital silence).
Translations are machine drafts (script.<lang>.md headers say
so), sentence-aligned 1:1 (10/10/13/9 per language).

Collected finals (files/out/):
- ep21-hdr-color-data-episode-landscape-with-intro-outro.mp4 —
  24,278,401 bytes, 312.334 s
- ep21-hdr-color-data-episode-portrait-native-with-intro-outro.mp4 —
  17,796,753 bytes, 312.376 s

Chapters (chapters.md): 0:00 Intro · 0:10 The Wall at One ·
1:12 Anatomy of a Half Float · 2:24 Where Half Float Lives ·
4:04 Eight Bytes a Pixel.
