# Episode 18 — What is HDR10 and HDR10+? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py →
make_portrait_clips.py → build_umbrella.py → make_subtitles.py →
join_umbrella.py) to rebuild everything into `out/`.

Displayed as **Episode 18**. Inserted Dec 6, 2026 by owner decision
(the series was missing a dedicated HDR10/HDR10+ episode), between
HLOG (17) and Dolby Vision (19); the series is 30 episodes. Card hue
follows the DISPLAY number: hue(18) = 177.6° (golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 6, 2026): BUILD-READY, VM-verified short of the finals.
Per the standing workflow, NO final encode was run on the VM: the
deliverable finals come from the owner's clean Mac build —
`python3 clean_all.py ep18-hdr10-hdr10plus` then the PATH-prefixed
`build_all.py ep18-hdr10-hdr10plus`. Everything the Mac build needs
is in this folder and verified as listed below.

## SOURCE note
Narration is the owner-approved script draft of Dec 6, 2026
(files/doc-review/ep18-hdr10-script-draft-2026-12-06.md), used
VERBATIM — the owner approved the script Dec 6, 2026 and approves
the episode by watching the built video (721 words per the draft's
count, 730 by whitespace count; 4 beats: 1 The open baseline · 2
Metadata steers the curve · 3 Scene by scene · 4 An extra layer;
11/12/12/9 sentences). panels.NARR was verified byte-identical to
the draft's four quoted paragraphs at production time. Letter-spaced
TTS forms ("S T twenty eighty-six", "H D R ten plus", "Max C L L")
resolve in panels.DISPLAY to ST 2086 / HDR10+ / MaxCLL etc. Factual
anchors are in source.md (HDR10 announced Aug 2015 by the Consumer
Technology Association — the draft says "Consumer Technology
Association"; the body was still the Consumer Electronics
Association that month. ST 2086 published Oct 2014; MaxCLL/MaxFALL
are defined in CTA-861.3, not in ST 2086. HDR10+ announced by
Samsung + Amazon Video Apr 20, 2017; the Samsung/Panasonic/20th
Century Fox alliance formed Aug 28, 2017; ST 2094-40 standardises
the dynamic metadata.) FRONT-RUNNING: beat 4 points at the next
episode exactly as the draft does — the next system is never named
or explained anywhere in the episode.

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 6, 2026 via
  build-tools/umbrella_record.py (audio/ seeded with the siblings'
  1-second silent stub mp3s as name sources). Raw durations 59.60 /
  89.20 / 78.76 / 59.28 s; fitted (atempo 0.92) 64.78 / 96.96 /
  85.61 / 64.43 s (140–144 wpm fitted — no dragged or false-start
  takes; ASR similarity vs DISPLAY 0.925–0.961 per beat, closing
  lines exact, key passages spot-verified: "ST 2084" + "Rec. 2020"
  in beat 1, ST 2086 + MaxCLL/MaxFALL in beat 2, "ST 2094-40" and
  the three alliance names in beat 3).
- `clips/beatN.mp4` + `clips/portrait/beatN.mp4` — programmatic
  clips (make_clips.py / make_portrait_clips.py, PIL + numpy +
  stdlib only, 30 fps true unique frames, full segment length;
  rendered + frame-verified on the VM Dec 6, 2026). Beat 1 — the
  recipe assembles around the picture: 2014/2015 timeline, HDR10 /
  HDR10+ tags (HDR10+ dims as the episode gives the pair their
  own), PQ mini-plot drawing the real ST 2084 EOTF, chromaticity
  locus with the Rec. 2020 triangle, the 10-step bit ramp, the
  metadata block docking onto the frame; then the badge line and
  the widen to three HDR10 screens + an Ultra HD Blu-ray case.
  Beat 2 — the two metadata panels (mastering display per ST 2086;
  the film itself with the scan sweep, the flashing brightest
  pixel → MaxCLL 2,800, frame-average bars → MaxFALL 420), the
  locked pixel row, the absolute log bar (mastering 4,000 vs the
  television's 1,000), then the tone-curve plot whose curve is
  drawn FROM the metadata endpoints (planned knee curve hitting
  (2,800 → 1,000) exactly; a value travels it; in/out gradient
  strips), and the metadata-off pass redrawing the same plot as a
  hard clip, then as a uniform squash. Beat 3 — one static curve
  planned around the 4,000-nit explosion over an 8-scene strip
  whose candlelight outputs sit squeezed at the bottom; the 2017
  alliance banner; then per-scene metadata blocks drop onto every
  scene and the plot rescales and re-draws per scene as the
  playhead steps through, closing on the candle scene and the
  explosion each planned as itself. Beat 4 — one stream card with
  the static envelope above and the dynamic envelope below; then
  two televisions in sync: the HDR10 set drops the dynamic layer
  and draws one fixed curve, the HDR10+ set lights both envelopes
  and re-draws its curve at every scene change; the stage dims for
  the closing lines (the next system is never named or depicted).
  STANDARD-NAME CHIPS (standing rule): CTA-861.3 (shown only,
  never spoken) and ST 2084 in beat 1; ST 2086, MaxCLL, MaxFALL in
  beat 2; ST 2094-40 in beat 3 — all timed to the ASR word onsets
  in timings.json, verified visible in extracted frames in both
  orientations. Full mentions audit at production: every other
  spoken designation is covered by a permanent on-screen label
  (HDR10/HDR10+ tags, "PQ curve", "Rec. 2020 colour", the Panel A/B
  callouts, the beat-4 envelope labels).
- `timings.json` — ASR-anchored timings (make_timings.py,
  faster-whisper small, word timestamps; cache
  /tmp/ep18-hdr10-asr-cache). The number-expansion patch handles
  2000-series years ("twenty fifteen") and any other ≥1000 number
  digit-by-digit ("2094-40" → "twenty ninety-four" + "forty"),
  which the stock expansion crashed on.
- `subtitles/` — 8 plain SRTs + 8 Studio SRTs from
  make_subtitles.py (cue counts: en 77, fr 86, es 79, it 80,
  pa 84, pt-br 80, pt-pt 83, zh 109), all sentence-aligned 1:1 with
  the English (11/12/12/9 sentences per beat). Studio files
  (`hdr10.<lang>.studio.srt`) carry the +10 s intro-card shift for
  all eight languages. Translated scripts script.<lang>.md exist
  for fr/es/it/pa/pt-br/pt-pt/zh (machine-draft header; Spanish
  neutral tú, no voseo; pt-BR and pt-PT genuinely distinct —
  "tela/faixa" vs "ecrã/gama", PT-PT "estar a" forms). NO Hindi
  track (owner's call, standing). Translated DUBS were not
  recorded (separate later step, series-wide).
- Intro/outro cards at hue 177.6° via build-tools/make_intro_
  cards.py / make_outro_cards.py (verified Dec 6, 2026 from
  extracted frames: 10.000 s intros, 6.000 s outros, title-first,
  portrait block clear of the caption band).
- TAIL_PAD = {1: 0.16, 2: 0.40, 3: 0.10} in panels.py (mirrored
  in build_umbrella.py via panels, and in both clip files' segment
  lengths) — sized from the takes' measured fitted trailing tails
  (0.57 / 0.33 / 0.63 s) for ~0.73 s of join air; segment tails are
  padded in the audio chain — never bare digital silence past the
  narration's own floor.

## Audio chain (build_umbrella.py)
Modelled on the Dec 4 program (ep16-pq) with the ep9-lut timestamp
fixes: loudnorm (I=-16, TP=-1.5, LRA=11) + gentle compressor,
aresample=48000:async=1 + asetpts rebase after loudnorm, graph
headroom + muxer -t so no AAC tail frames drop. Portrait segments
take video from the native portrait clips and audio from the
finished landscape segments (the ep15-hdr arrangement: aresample
async + asetpts + atrim + apad, no second loudnorm). Plains are
assembled by DECODING (assemble_plain — never stream-copy concat)
and named `out/ep18-hdr10-hdr10plus-landscape.mp4` /
`out/ep18-hdr10-hdr10plus-portrait-native.mp4` for join_umbrella.py.

## Dec 6, 2026 — production + VM verification (build-ready)

Timeline (fitted, from timings.json + TAIL_PAD): segments 64.94 /
97.36 / 85.71 / 64.43 s; plain 312.44 s both orientations; expected
with-intro-outro final ≈ 329.4 s (10.00 s card + plain + the join's
freeze/xfade ending + 6.00 s outro). Chapters: 0:10 The open
baseline / 1:14 Metadata steers the curve / 2:52 Scene by scene /
4:18 An extra layer (chapters.md).

Test segments built on the VM Dec 6, 2026 (build_segment /
build_portrait_segment only — no plains, no finals): measured
64.97 / 97.37 / 85.73 / 64.47 s in BOTH orientations (≤0.04 s off
target). Headers verified in the built segments: the landscape
brief header is present at 1.0 s and gone at 4.5 s; the portrait
persistent header coexists with the beat-2 ST 2086 chip (chip at
y≈1010, header at the top — no overlap). One build defect was
found and fixed during this verification: the header PNG went in
as a single-frame input, so the fade froze it at alpha 0 and no
header ever appeared; both segment builders now pass the header
with `-loop 1`.

## Dec 7, 2026 — Mac build verified + STAGED Unlisted (pre-fix cut)

The owner's Mac clean build verified clean Dec 7, 2026 (build-log:
SUMMARY OK; finals 329.53 s video / 329.50 s audio in both
orientations; 8 subtitle tracks embedded; join self-checks OK).
Staged Unlisted the same day from that Mac final:
https://youtu.be/eVJuI_VH1RE — 5:29, full package verified (title /
description / chapters as in the checklist instance, 15 tags,
Science & Technology, Not made for kids, AI disclosure Yes, custom
thumbnail applied, end screen → series playlist, all 8 subtitle
tracks with plain French/Spanish labels and the pt-BR/pt-PT split;
NOT added to any playlist). **This staging is the PRE-FIX cut**: it
predates the two beat-1 fact-check corrections applied later on
Dec 7, 2026 (Consumer Electronics Association wording; the Ultra
HD Blu-ray mandatory-baseline wording — see the fact-check fix
entry in this manifest). After the owner's clean rebuild of the
corrected episode, a corrected upload replaces this staging and
this upload is deleted/superseded — the same pattern as the
Ep15/16/17 staged uploads. Publish (flip to Public + playlist
append + Ep17 chain edits) only on the owner's go.

## Dec 7, 2026 — HDR fact-check fixes (owner-approved) + capitalization sweep

Source: files/doc-review/hdr-block-fact-check-2026-12-07.md;
owner decision Dec 7, 2026: fix the wrong line and all 7
imprecise ones. This episode carries 2 of the 8 fixes, both in
beat 1, applied by single-sentence splices (Rueful Umbrella,
speech-RMS level match, ASR word-edge cuts, pauses preserved,
5 ms crossfades; pre-fix take kept as
audio-umbrella/beat1-pre-fact-check.bak.mp3):

1. Beat 1 (MINOR) — the Aug 2015 announcer named as the
   Consumer Electronics Association ("the body now called the
   Consumer Technology Association"), which is what it was
   called until its Nov 2015 rename. Gain 1.092; +4.11 s.
2. Beat 1 (IMPRECISE) — OLD: "…the baseline format on every
   Ultra H D Blu-ray…" NEW: "…the mandatory baseline of Ultra
   H D Blu-ray — every H D R disc carries it, and every player
   has to play it…" Gain 0.990; +3.91 s.

Take 59.60 → 67.62 s total; full-take ASR similarity 0.996;
built seg1 verified (both new lines read correctly).
script.md, panels.py (NARR) and make_subtitles.py updated,
every other sentence byte-identical; timings.json regenerated;
the portrait _FIT table updated for beat 1 (64.783 → 73.500);
subtitles regenerated in all 8 languages (en 79 · fr 88 ·
es 80 · it 80 · pt-br 81 · pt-pt 85 · zh 111 · pa 86 cues)
with Studio SRTs generated by make_subtitles.py itself.
Segments (VM test build): 73.67 / 97.37 / 85.73 / 64.47 s;
chapters: beats 2–4 now start 1:23 / 3:01 / 4:26; corrected
finals ≈ 338.3 s. The staged upload
https://youtu.be/eVJuI_VH1RE is the PRE-FIX cut and is replaced
after the owner's clean rebuild.

CAPITALIZATION (Context.md standard 17): headers to Title Case
("The Open Baseline", "Metadata Steers the Curve", "Scene by
Scene", "An Extra Layer"); sentence-style annotations
capitalized — including the owner's three examples from the
staged cut: "One curve for the whole film", "Planned around
the explosion — 4,000 nits", "Candlelight squeezed into the
bottom of the range"; noun-phrase labels to Title Case
("Mastering Display Colour Volume", "Maximum Content Light
Level", "Maximum Frame-Average Light Level", "White Point",
…). All clips re-rendered in both orientations.

TEXT OVERLAP (owner-spotted on the staged cut, ~3:18–3:20,
read by him as overlapping captions): diagnosed Dec 7, 2026 —
the two lines are the beat-3 diagram's own annotations, and
their draw windows overlapped in make_clips.py /
make_portrait_clips.py ("The description is true." drawn
A[4]<=t<A[6] while "It is just true about the wrong scene."
draws from A[5], same anchor). The same stacking bug was
found and fixed in two more spots: beat 3's closing pair
(open-ended t>= windows at one anchor) and portrait beat 2's
phase-3 header (drawn over the previous header from A[9];
landscape had the correct gate). Windows now end where the
next line begins (Context.md standard 18); beat-3 clips (both
orientations) and portrait beat 2 re-rendered, segments
rebuilt, frames verified clean at 29 s / 84 s (landscape) and
85 s (portrait beat 2). Separately verified: every embedded
mov_text stream in the Ep15–19 finals is cue-identical to its
Studio SRT with zero timing overlaps — the mux path is clean.
