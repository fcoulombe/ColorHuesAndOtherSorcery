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
  (HDR10/HDR10+ tags, "PQ curve", "Rec. 2020 color", the Panel A/B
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
("Mastering Display Color Volume", "Maximum Content Light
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

CINEMATIC REDO (owner order Dec 28, 2026 — HDR section redo;
design: files/doc-review/hdr-cinematic-redo-design-2026-12-28.md).
RE-SKIN, NOT RE-DESIGN (owner directive Dec 28, 2026): every
demonstration of the previous build survives in substance —
recipe assembly (B1), ST 2086 + MaxCLL/MaxFALL steering with
clip-vs-squash failure passes (B2), static-vs-scene-by-scene
(B3), the two-TV layer test (B4), including the original phase
gates and sentence anchors. Only make_clips.py changed;
narration, audio, subtitles, timings and cards untouched.
Per beat (plate + composite):
- B1 "The Open Baseline" — plate-cinema (theater, projector
  beam) full-bleed; the recipe assembles around a REAL film
  frame (plate-canyon: blazing sun + deep shadow in one frame)
  where the old build used a synthetic gradient "day" scene:
  timeline + two name pills (gated M1 hdr_gate so the headline
  never collides with the top-zone text), PQ mini-plot drawing
  the real ST 2084 EOTF, Rec. 2020 locus panel, 10-bit ramp,
  metadata dock, badge lock; stage B: three screens + disc
  case, all showing the canyon frame.
- B2 "Metadata Steers the Curve" — plate-window full-bleed
  (blown window against a black room: genuine extreme range
  in frame). ST 2086 panel + the film panel as glass panels
  over the plate; MaxCLL/MaxFALL MEASURED off the plate's own
  pixels (method: decode to linear light via the sRGB EOTF,
  Y = 0.2126R+0.7152G+0.0722B, scaled so the mastering peak
  4,000 nits = 1.0; full-res, all 240 frames): MaxCLL =
  4,000 nits (the sun flare saturates the master), MaxFALL =
  572 nits — replacing the old build's illustrative
  2,800/420. The tone curve is drawn from those endpoints and
  the PLATE ITSELF is re-graded through it live (per-channel
  LUTs in linear light): planned grade, then metadata-off
  passes — hard clip (the window genuinely blows to flat
  white) and uniform squash (the whole plate dims flat) —
  then the planned curve and grade return for the closing
  line. Pixel-row lock, absolute bar, TV bar and in/out
  strips kept from the original demonstration.
- B3 "Scene by Scene" — film strip of REAL plates over a
  plate-candles backdrop: six scenes (candles ×3 segments,
  plate-night, plate-fireworks, plate-window), each labeled
  with its MEASURED MaxFALL (248 / 40 / 224 / 410 / 567 /
  242 nits; every plate's MaxCLL saturates at 4,000, so
  MaxFALL is the honest per-scene discriminator). Static
  phase: all outputs graded through the one curve planned
  around 4,000. Dynamic phase: per-scene metadata blocks
  drop, the curve re-draws at each cut (anchor rule: the
  scene's measured MaxFALL maps to 500 display nits,
  highlights roll off to MaxCLL 4,000 → 1,000), and each
  output cell shows the scene's own frame re-graded through
  its own curve — the candle scene visibly re-grades at its
  cut. Alliance banner and ST 2094-40 chip kept.
- B4 "An Extra Layer" — plate-tvroom (glowing TV in a dark
  room). Phase 1: one stream card (plate-window frames)
  between the static/dynamic envelopes. Phase 2: two TV
  panels side by side playing the same cycling stream
  (window 572 / candles 249 / fireworks 412, measured
  MaxFALL, 3.4 s cycle): the HDR10 screen graded through
  the one fixed static curve, the HDR10+ screen re-graded
  through each scene's own curve, mini-curves re-drawing at
  every cut. (plate-neon is not in this episode's set; the
  stream uses window/candles/fireworks frames per the
  design doc.)
GRADE (owner art direction Dec 28, 2026 — deep contrast and
shine): plates chosen for genuine in-frame range (a specular
source and a near-black region in the same shot); grades are
punchy — deep blacks with shadow detail, brilliant speculars.
Backdrop dims use power-curve LUTs that deepen blacks and
hold highlights (B3 candles γ1.8, B4 room γ1.3), never flat
multiplies. The planned grades keep the plates' contrast;
the squash pass is deliberately the opposite — a uniform
4:1 linear squash that reads as a grade failure, dim and
flat against the planned curve; the clip pass genuinely
blows the window out.
TEXT (text-fix-patterns-2026-12-27.md): M1 hdr_gate on B1's
top-zone lines; M2 end-gated band lines (B2/B3 closers, B4
successive lines); M3 clearance — glass panels over plates,
a scrim behind B1 stage-B headlines where they cross the
white cinema screen, dark pills behind B4's TV labels where
the room's bright TV sits behind the text, extended backing
behind B4's mini-plot labels; M5 single owner of the bottom
zone per beat; M6 shrink-to-fit chips. Two proof-pass fixes
after reading master frames: the stage-B scrim and the B4
label pills (run 3).
BUILD: Mac build.py under the HDR lock (runs 1–3, Dec 28,
2026; run 1's join failed on a stale pre-rename plain in
out/, removed in run 2; run 3 = the two text fixes). Finals:
landscape 338.233 s, portrait 338.233 s, 8 subtitle streams
each (ffprobe-verified). Cards untouched (Mac card mtimes
Dec 28 05:02–05:03, the hue-v2 wave; the build only reads
them). NOTE: portrait visuals come from make_portrait_clips.py,
which the ONLY-make_clips rule left unchanged — the portrait
master carries the previous diagram register at the same
canonical duration/subtitles. Proof frames:
files/hidden_files/hdr-cinematic-backup-2026-12-28/proof/hdr10-hdr10plus/
(64 frames: beat-start dense sets, band anchors, B2
clip/squash/planned passes, B3 candle cut — all read).
Package: files/publishing/staging/hdr-section/ep18-hdr10-hdr10plus/
(landscape master md5 0fe1b60905c3b0009bb2ede9759d6479,
thumbnail from the settled intro card, description.txt,
subtitles/ ×24 unchanged).

PORTRAIT RE-SKIN (Dec 28, 2026 — follow-up to the cinematic
redo above; the landscape entry's closing NOTE is superseded
for portrait). ONLY make_portrait_clips.py changed; narration,
audio, subtitles, timings and cards untouched. The portrait
build now mirrors the new landscape beat by beat in native
portrait composition (plates cover-cropped to 720×1280; main
content y 190..840, closing text y 1010..1160, clear of the
caption band; the persistent portrait header zone y < 190
stays empty of in-scene text, per the portrait build's
existing convention):
- B1 — plate-cinema stage; recipe around the REAL
  plate-canyon film frame (timeline, HDR10/HDR10+ tags, PQ
  mini-plot and Rec. 2020 locus as glass panels, 10-bit
  ramp, metadata dock, badge lock); stage B: three screens
  + disc case in a 2×2 grid, all showing the canyon frame,
  headline scrim as in landscape.
- B2 — plate-window full-bleed as the film. ST 2086 panel +
  film panel as glass panels; MaxCLL/MaxFALL MEASURED off
  the plate's pixels (landscape measurement: MaxCLL 4,000 /
  MaxFALL 572 — this file's old illustrative 2,800 / 420 are
  gone; panel-B thumbnails and frame averages are measured
  live from the plate, the brightest-pixel flash sits at the
  measured argmax). Phases as before (panels → pixels/bars
  → curve plot, the tall frame's existing structure); in
  phase 3 the PLATE ITSELF re-grades through the curve on
  stage (planned → hard clip → uniform squash → planned
  returns), visible below/through the glass plot panel.
- B3 — film strip of REAL plates over a plate-candles
  backdrop (γ1.8 punch dim): six scenes in a 3×2 grid
  (candles 248 / night 40 / candles 224 / fireworks 410 /
  window 567 / candles 242, measured MaxFALL labels on dark
  pills inside each frame's foot), each cell carrying its
  graded output band under the raw frame (static curve for
  all in the static phase; per-scene curves in the dynamic
  phase — the candle cell re-grades at its own cut).
  Metadata blocks dock onto each cell's top edge (the tall
  frame's row pitch has no free row above row 2). Static
  curve pinned by MaxCLL 4,000, landscape anchor rule in
  the dynamic phase; alliance banner + ST 2094-40 chip kept.
- B4 — plate-tvroom (γ1.3 punch dim). Phase 1: stream card
  of plate-window frames between the static/dynamic
  envelopes (landscape wording on both). Phase 2: two TV
  panels side by side playing the same cycling stream
  (window 572 / candles 249 / fireworks 412): HDR10 graded
  through the fixed static curve, HDR10+ re-graded per
  scene, mini-curves + "Re-drawn — peak NNN" labels;
  dark pills behind the TV labels and the under-TV notes,
  and a scrim behind the phase-1 closing line (M3 — in the
  tall cover-crop the room's own TV picture is bright
  behind all three).
BUILD: Mac, portrait-only chain under the HDR lock (waited
47 min for a sibling build; acquired 17:56 EST, Dec 28,
2026): make_portrait_clips.py (curve anchors OK; beats
73.66 / 97.36 / 85.71 / 64.44 s) → portrait segments from
the new clips (landscape segments read from cache only —
never rebuilt) → portrait plain (321.233 s) → portrait
join only. Finals: portrait master 338.233 s, 8 subtitle
streams (ffprobe-verified), md5
dc25127e43a68d173534be372ae3452d (was
37d63238c854e229d484e1212a794b3c). LANDSCAPE MASTER
UNCHANGED: md5 0fe1b60905c3b0009bb2ede9759d6479 before
and after (the landscape plain/master were never
re-joined). Cards untouched. Proof frames (22, from the
portrait master: every beat start +0/+3.8, B2
planned/clip/squash/closing, B3 static/dynamic/fireworks
cut/candle cut/closing, B4 phase 1/TVs/closing — all read
for collisions against the persistent header and the
caption zone): files/hidden_files/hdr-cinematic-backup-
2026-12-28/proof/hdr10-hdr10plus-portrait/. Package
unchanged (it carries the landscape master only).
