# Episode 21 — What is BC6H? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 21**. Second of the owner's Dec 3, 2026 pair
of focused HDR-texture episodes (with Episode 20, "What is RGBM?"),
after RGBM and before Episode 22 (What is Light and Perception?).
29-episode order, Dec 4, 2026. Card hue follows the DISPLAY number:
hue(21) = 230.2° (golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 4, 2026): BUILD-READY, VM-verified short of the finals.
Per the owner's Dec 4 steering, NO final encode was run on the VM:
the deliverable finals come from the owner's clean Mac rebuild —
`python3 clean_all.py ep21-bc6h` then the PATH-prefixed
`build_all.py ep21-bc6h`. Everything the Mac build needs is in this
folder and verified as listed below; `out/` is intentionally empty.

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep-bc6h-script-draft-2026-12-03.md), used
VERBATIM — no wording changes were needed in production (643 words,
4 beats: 1 A format built for HDR · 2 How the block works · 3 Where
BC6H lives · 4 Compression, or a trick; 10/9/8/8 sentences). The
draft header's "Episode 20" is the pre-renumbering number; the
settled number is 21 (header text is not narration). "B C six H",
"B C seven", "B P T C", "H D R", "L D R" and "R G B M" are
letter-spaced in the TTS text; DISPLAY carries BC6H / BC7 / BPTC /
HDR / LDR / RGBM via panels.DISPLAY replacements. The API spellings
(VK_FORMAT_BC6H_UFLOAT_BLOCK / VK_FORMAT_BC6H_SFLOAT_BLOCK) and the
bit arithmetic (128 bits per 4×4 block = 8 bits per pixel) are
ON SCREEN only (beat 1's clip), never spoken. Factual anchors are
in source.md (BPTC family; UF16/SF16; half float tops out at
65,504; uncompressed half float = 8 bytes per pixel vs BC6H's
1 byte per pixel; fourteen spec modes stay bookkeeping, not story;
no alpha channel — alpha belongs to BC7).

Deviations from the draft: NONE in the narration. On screen, two
layout compressions of the draft's visual notes, for the record:
beat 1's two mode glosses ("for light and colour, which never go
below zero" / "for data that can") are carried by the narration;
the clip shows the compact name + value-range rows so the lower
frame stays collision-free. Beat 4's platform strip renders as two
lines ("desktop and console — BC6H is there ✓" / "eight-bit-only
hardware — RGBM, the trick stays") instead of tick columns.

## Inputs
- `script.md` — narration per beat (extracted programmatically
  from the draft, guaranteeing verbatim); `panels.py` carries the
  same text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 56.72 / 69.64 /
  62.32 / 55.88 s; fitted (atempo 0.92) 61.65 / 75.70 / 67.74 /
  60.74 s (145 / 141 / 143 / 153 wpm fitted; ASR transcripts match
  the script — only spelling/punctuation normalisation differs).
  Beat 4 was re-recorded once: take 1 ran 53.84 s raw (159 wpm
  fitted, too brisk) and was replaced by the 55.88 s take.
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length; rendered + frame-verified on the VM Dec 4, 2026): beat 1
  — the same HDR sky texture twice, priced (half float 8 bytes per
  pixel vs BC6H 1 byte per pixel); the BC6H copy grows a visible
  4×4 block grid with one block highlighted; a straight, even
  value ramp runs 0 → 65,504 with no curve drawn on it; the two
  Vulkan spellings and the unsigned/signed half ranges appear as
  on-screen text. Beat 2 — one 4×4 block magnified: endpoint
  swatches anchor a gradient bar, the sixteen cells light up one
  at a time with their index numbers and snap to their blend
  points, a read head travels the bar; then a partition line cuts
  diagonally through the block, a second endpoint pair and
  gradient appear, and the smearing edge snaps sharp; closing
  chips carry the lossy-but-precise line, the free texture-unit
  decode, and correct filtering of decoded linear light. Beat 3 —
  a reflective sphere samples an environment map of a bright sky
  (sampling pulses travel map → sphere) while the cost readout
  ticks down from 8 bytes per pixel to 1 byte per pixel; HDR
  lightmap and HDR source texture cards join, stamped "linear
  light, compressed"; an alpha slot beside the RGB cells is
  crossed out ("BC6H is colour only — no alpha channel") and BC7
  takes the alpha instead. Beat 4 — the two-column BC6H-vs-RGBM
  comparison builds row by row (BC6H: hardware decompresses at
  sampling / filtering averages decoded light / nothing in your
  shader / linear light from the start — no dial, no decode;
  RGBM: an ordinary eight-bit texture / multiplier parked in
  alpha / one multiply in your shader — filtering runs on encoded
  values), the verdict lines land ("one is compression" / "the
  other is a trick"), and the platform strip closes it.
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache /tmp/ep21-bc6h-asr-cache).
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 82, fr 73, es 68, it 66, pt-br 66, pt-pt 62,
  zh 55, pa 66), all sentence-aligned 1:1 with the English
  (10/9/8/8 sentences per beat), tiling the plain's 266.80 s
  exactly. Translated scripts script.<lang>.md exist for
  fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header; Spanish
  neutral tú, no voseo; pt-BR and pt-PT genuinely distinct).
  NO Hindi track (Ep9/Ep17 precedent; Hindi is the owner's
  separate call). Translated DUBS were not recorded (separate
  later step, series-wide).
- Intro/outro cards at hue 230.2° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first; frame-verified in both orientations).
- TAIL_PAD = {1: 0.23, 2: 0.38, 3: 0.36} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.50 / 0.35 / 0.37 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep9) — never bare digital
  silence.

## Audio-chain fixes inherited from Ep9's build_umbrella.py
Kept exactly as the model episode: loudnorm PTS fix
(`apad,atrim,apad=whole_dur` — sample-exact segment narration),
graph-trimmed streams with 0.3 s of mux headroom (no dropped AAC
tail frames), portrait audio led by `aresample=48000:async=1` +
asetpts rebase, and plains assembled by DECODING (assemble_plain —
never stream-copy concat). The compressor + measured loudnorm +
residual-trim chain targets −16 LUFS / TP −1.5.

## Dec 4, 2026 — production + VM verification (build-ready)

Timeline (fitted, from timings.json + TAIL_PAD): segments 61.88 /
76.08 / 68.10 / 60.74 s; expected plain 266.80 s both orientations;
expected with-intro-outro final ≈ 283.8 s (10.00 s card + plain +
1.0 s end hold + 6.01 s outro). Chapters: 0:10 A format built for
HDR / 1:12 How the block works / 2:28 Where BC6H lives / 3:36
Compression, or a trick (chapters.md).

Encode chain proven on ONE beat's real segment (per the owner's
no-VM-finals steering): beat 1's landscape segment built in /tmp
through build_umbrella.py's own functions and ffmpeg recipe —
61.95 s, h264 + AAC stereo 48 kHz, integrated loudness −15.99 LUFS
(TP −3.23 dBTP); its portrait segment (blurred pad + persistent
banner + burned captions) built the same way — 61.90 s. Test join
(intro card + test plain, stream copy) embedded exactly 8 mov_text
subtitle streams via join_umbrella.embed_subs (eng first/default,
spa, fra, ita, pan, por ×2, zho). Frame-verified from the RENDERED
clips and test segments, both orientations: beat 1 priced pair +
block grid + straight ramp + mode rows + API spellings, beat 2
magnified block + endpoints/indices + partition + decode chip,
beat 3 env map + sphere + ticking cost readout + cards + crossed
alpha slot, beat 4 comparison table + verdict + platform strip;
portrait persistent banner inside the x 72..648 safe zone, burned
captions in the MarginV 330 zone clear of the content band;
intro/outro cards at hue 230.2°. Five label collisions found in
the authored frames were fixed at the source in make_clips.py and
the affected beats re-rendered (beat 1 stored/mode/API stack and
ramp end label ×3, beat 2 read-head label vs "endpoint B", beat 3
card title width + alpha stack + "1 bytes" grammar, beat 4
platform strip markers). NOT LAUNCHED — launch is the owner's
call. The owner's Mac rebuild owns the deliverable finals:
`python3 clean_all.py ep21-bc6h` then the PATH-prefixed
`build_all.py ep21-bc6h`. Mac sync: script.md was written to the
Mac by device files.write on Dec 4, 2026 and byte-verified
(4,802 B — the Mac was online); the remaining inputs flush via
the dashboard cron / the owner's rebuild.

## Dec 6, 2026 — Folder renamed

Folder renamed ep21-bc6h → ep22-bc6h so the folder slug matches the episode number (Ep22), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 44 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).


## Dec 14, 2026 — Cinematic plate rework, beats 1 and 3 (test segments only)

Per the owner's cinematic-footage-first ruling (Dec 14, 2026) and the
approved Ep23 proof shot: the generated HDR sky plate (golden-hour sky
mirrored in a calm lake, 1280x720, 24 fps, 10 s) is copied into
clips/plate-sky.mp4 and now carries beat 1 up to the ramp phase and
all of beat 3, read through a PlateReader (ffmpeg rawvideo pipe,
PIL + numpy + stdlib only) and ping-ponged slowly — beat 1 at 0.35x,
beat 3 at 0.40x — so there is no loop join. make_clips.py only;
beats 2 and 4 are byte-identical to before (verified), as is beat 1's
ramp/spellings/modes phase.

Beat 1 overlays on the existing cues: the two prices as solid chips
(Half float — 8 bytes per pixel; BC6H — 1 byte per pixel, gold edge),
the 8x8 block grid growing over a translucent panel at A[2] with one
block highlighted, "Stored in 4×4 blocks" / "128 bits per block =
8 bits per pixel" at A[3], "The difference is what those bits mean"
at A[4]. Beat 3: the plate IS the environment map — the drawn env
panel, sampling rays and sphere are gone; the caption, the size
readout ticking 8 → 1 byte per pixel (same logic), the two use cards
and the missing-alpha block (shifted up to by=520 so its lines sit on
the gradient band) ride as overlays on the same cues.

Clips re-rendered on the VM: beat1.mp4 61.97 s / 4,432,934 B (was
568,681 B), beat3.mp4 68.17 s / 9,869,586 B (was 711,290 B) — clip
durations unchanged. Full-episode test segments in
~/workspace/ep23-bc6h-testCINE/: landscape plain 266.858 s /
57,402,673 B, portrait plain 266.900 s / 35,081,023 B (plains exclude
the 16.97 s title/sting wrapper; 266.858 + 16.972 = 283.83 s, the
episode's exact published-length total). Frame-verified from the
built segments: beat 1 plate + chips, grid moment, beat 3 cards +
readout + alpha block, beat 2 block diagram and beat 4 comparison
table untouched, portrait derivation (header + plate + burned
captions + readout) correct. NOT in the staged cut — the Mac rebuild
owns the finals; verdict pending the owner's review of the test
segments.

## Dec 19, 2026 — Renumbered: Episode 23 → Episode 22

Owner decision Dec 19, 2026: H.273 / CICP moved from Episode 21 to
Episode 29 (before the rainbow finale); every episode after it
shifted down one, so BC6H is now Episode 22. Folder renamed
ep23-bc6h → ep22-bc6h (two-phase rename); in-folder slug references
updated throughout (including the header comment that now reads
"Episode 21's RGBM"). Intro and outro cards regenerated at the new
number's golden-angle hue, 7.7° (was 145.2° at Episode 23).
Rebuilt on the VM the same day (owner away from his Mac; VM builds
authorized for now): landscape 283.875 s, portrait 283.933 s,
8 subtitle tracks (pt-BR/pt-PT split) — on the established totals.
Earlier entries in this manifest keep the old number/slug as
written at the time.
