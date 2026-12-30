# Episode 18 — What is HLOG? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 18**. The "log" episode of the owner's
Dec 3, 2026 HDR arc ("an episode to take apart pq, then log, then
dolby vision" — the owner's "log" is HLG, Hybrid Log-Gamma), after
Episode 17 (What is PQ?) and before Dolby Vision (19), with the
RGBM and BC6H pair following as Episodes 20–21. 29-episode order,
Dec 4, 2026. Card hue follows the DISPLAY number: hue(18) = 177.6°
(golden-angle table in build-tools/make_intro_cards.py).

STATUS (Dec 4, 2026): BUILD-READY, VM-verified short of the finals.
Per the owner's Dec 4 steering, NO final encode was run on the VM:
the deliverable finals come from the owner's clean Mac rebuild —
`python3 clean_all.py ep18-hlog` then the PATH-prefixed
`build_all.py ep18-hlog`. Everything the Mac build needs is in this
folder and verified as listed below; `out/` is intentionally empty.

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep18-hlog-script-draft-2026-12-03.md), used
VERBATIM — no wording changes were needed in production (609 words,
4 beats: 1 The other transfer function · 2 The hybrid curve · 3
Scene-referred, no metadata · 4 Two siblings, two problems;
12/8/9/9 sentences; verified by diffing script.md and panels.NARR
against the draft beat by beat, Dec 4, 2026). "H L G", "P Q",
"B B C", "N H K", "S D R", "H D R" and "O O T F" are letter-spaced
in the TTS text; DISPLAY carries HLG / PQ / BBC / NHK / SDR / HDR /
OOTF / BT.2100 / BT.2020 via panels.DISPLAY replacements. The
title spelling "HLOG" is the owner's (Dec 3, 2026) and belongs to
the title and on-screen text; the narration speaks the letters.
HLG is scene-referred and relative where PQ is absolute; it
carries no metadata at all; the curve's constants and the OOTF
formula are ON SCREEN only, never spoken. Factual anchors are in
source.md (HLG developed by the BBC and NHK, standardized with PQ
in ITU-R BT.2100 / ARIB STD-B67; piecewise square-root segment up
to signal 0.5, natural-log segment above; nominal 1,000-nit
reference; OOTF system gamma γ = 1.2 + 0.42 × log10(Lw / 1000);
no metadata of any kind in BT.2100 for HLG).

On-screen layout fixes made during production (spoken text
untouched): frame verification of the authored clips found label
collisions, fixed at the source in make_clips.py — stamp boxes in
beat 1 now carry a solid background so feed lines no longer cross
the constraint text, and the older-SDR-set / phone screens moved
clear of the PQ inset; beat 2's axis label, knee label and
doubling annotation moved into clear space and the SDR inset box
grew so its captions sit inside it; beat 3's "display stretches
it" line moved into the clear band between the OOTF blocks and
the metadata row, and the OOTF caption pair moved right and down
a size so it no longer overlaps the HLG metadata slot; beat 4's
metadata envelope grew so its two text lines sit inside it, the
absolute-ruler label moved below the finished-film box, the "one
feed" label moved beside its arrow, the SDR screen title was
shortened to fit its panel, and the two closing trade notes now
stack centred over the HLG half (they previously overlapped each
other and ran off the right edge) with the hybrid mini-curve
shifted down to clear them.

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 63.00 / 53.88 /
  57.12 / 57.32 s; fitted (atempo 0.92) 68.48 / 58.57 / 62.09 /
  62.30 s (150 / 148 / 137 / 146 wpm fitted — no dragged or
  false-start takes; ASR transcripts match the script).
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length; rendered + frame-verified on the VM Dec 4, 2026): beat 1
  — a broadcast tower sends one signal to a fan of screens (HDR
  television, older SDR set, stadium screen, phone), the same
  waveform arriving unchanged at all of them, the broadcast
  constraints stamping on as they are named ("live", "one
  signal", "no grading pass", "no metadata worth trusting", "SDR
  sets still watching"), a greyed PQ inset marked "mastered
  content — the other problem"; on-screen Hybrid Log-Gamma (HLG);
  BBC + NHK; ITU-R BT.2100. Beat 2 — the HLG curve draws itself in
  two strokes (cyan square-root/gamma segment to the knee at
  signal 0.5, gold logarithm above, flattening so each doubling of
  light takes the same signal step, ×1/×2/×4/×8 markers), the
  piecewise definition in a side panel (shown, never spoken), and
  an SDR inset whose highlight rolls off along the log segment
  instead of clipping against the dashed pure-gamma extension.
  Beat 3 — one HLG signal (bar labelled "not a number of nits")
  feeds a 500-nit and a 2,000-nit panel, the bar stretching to a
  different height in each over the same scene picture; an OOTF
  block in each display with its system-gamma dial higher on the
  brighter panel (formula on screen); a metadata envelope fills
  on a ghosted PQ path while the HLG path's slot stays empty,
  stamped "no metadata". Beat 4 — split screen: the PQ pipeline
  (grading suite, finished film with its metadata envelope,
  absolute ruler 0 / 92 / 10,000 nits with the PQ curve, one
  display tone mapping down) against the HLG pipeline (live
  camera, one feed, the same scene landing in HDR on one screen
  and as an ordinary picture on the SDR screen), the hybrid curve
  under the HLG side, closing line "neither curve is the better
  one — each fits its pipe".
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache /tmp/ep18-hlog-asr-cache).
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 73, fr 64, es 65, it 65, pt-br 62, pt-pt 61,
  zh 55, pa 59), all sentence-aligned 1:1 with the English
  (12/8/9/9 sentences per beat), tiling the plain's 252.47 s
  exactly (last cue end 00:04:12,475). Translated scripts
  script.<lang>.md exist for fr/es/it/pt-br/pt-pt/zh/pa
  (machine-draft header; Spanish neutral tú, no voseo; pt-BR and
  pt-PT genuinely distinct). NO Hindi track (Ep9/Ep17 precedent;
  Hindi is the owner's separate call). Translated DUBS were not
  recorded (separate later step, series-wide).
- Intro/outro cards at hue 177.6° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first; frame-verified in both orientations).
- TAIL_PAD = {1: 0.23, 2: 0.49, 3: 0.32} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.50 / 0.24 / 0.41 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep9/Ep17) — never bare
  digital silence.

## Audio-chain fixes inherited from Ep9's build_umbrella.py
Kept exactly as the model episodes: loudnorm PTS fix
(`apad,atrim,apad=whole_dur` — sample-exact segment narration),
graph-trimmed streams with 0.3 s of mux headroom (no dropped AAC
tail frames), portrait audio led by `aresample=48000:async=1` +
asetpts rebase, and plains assembled by DECODING (assemble_plain —
never stream-copy concat). The compressor + measured loudnorm +
residual-trim chain targets −16 LUFS / TP −1.5.

## Dec 4, 2026 — production + VM verification (build-ready)

Timeline (fitted, from timings.json + TAIL_PAD): segments 68.71 /
59.06 / 62.41 / 62.30 s; expected plain 252.47 s both orientations;
expected with-intro-outro final ≈ 269.5 s (10.00 s card + plain +
1.0 s end hold + 6.01 s outro). Chapters: 0:10 The other transfer
function / 1:19 The hybrid curve / 2:18 Scene-referred, no
metadata / 3:20 Two siblings, two problems (chapters.md).

Encode chain proven on ONE beat's real segment (per the owner's
no-VM-finals steering): beat 1's landscape segment built in /tmp
through build_umbrella.py's own functions and ffmpeg recipe —
68.75 s container (68.71 s decoded in the assembled plain), h264 +
AAC stereo 48 kHz, integrated loudness −16.00 LUFS (TP −3.91
dBTP); its portrait segment (blurred pad + persistent banner +
burned captions) built the same way — 68.73 s, −16.02 LUFS
(TP −3.84 dBTP). Test join (intro card + test segment, stream
copy) embedded exactly 8 mov_text subtitle streams via
join_umbrella.embed_subs (eng first/default, spa, fra, ita, pan,
por ×2, zho). Frame-verified from the RENDERED clips and test
segments, both orientations: beat 1 tower + fan of screens +
stamps + PQ inset, beat 2 two-stroke curve + knee + doubling
markers + definition panel + SDR inset, beat 3 signal bar + two
panels + OOTF dials + metadata paths, beat 4 split pipelines +
ruler + hybrid curve + trade notes; portrait persistent banner
("The other transfer function") with ink inside the x 72..648
safe zone, burned captions in the MarginV 330 zone clear of the
content band; intro/outro cards at hue 177.6°. NOT LAUNCHED —
launch is the owner's call. The owner's Mac rebuild owns the
deliverable finals: `python3 clean_all.py ep18-hlog` then the
PATH-prefixed `build_all.py ep18-hlog`. Mac sync: script.md was
written to the Mac by device files.write on Dec 4, 2026 and
byte-verified (4,740 B — the Mac was online); the remaining
inputs flush via the dashboard cron / the owner's rebuild.

## Dec 6, 2026 — renumbered: Episode 18 → Episode 17 (swapchain move)

Owner decision (Dec 6, 2026): VK_EXT_swapchain_colorspace moves from
Episode 16 to Episode 19; this episode becomes **Episode 17**. Folder
slug unchanged. Intro + outro cards regenerated at the new golden-angle
hue 40.1° (was 177.6°); card frames verified on the VM (title "What is
HLOG?", chartreuse identity). Finals are NOT re-joined on the VM — the
owner's Mac build (plain `build_all.py ep18-hlog`, no clean needed:
cards feed only the join) produces them. Reference audit: this
episode's beat 1 "Last episode took apart P Q" stays CORRECT under the
new order (PQ is now Episode 16, immediately before).

## Dec 6, 2026 — launch package prepared (staging to follow)

Checklist instance created in publishing/publishing-checklist.md (mirrors
the Ep15 instance): title "What is HLOG?", description with chapters and
Previous → Ep16 (URL placeholder, filled in at staging), tags = core +
hlg, hybrid log-gamma, broadcast hdr, bbc, nhk, Facebook caption in the
settled format (Ep16 Reel URL placeholder pending the Feb 10, 2027 feed
launch). chapters.md CORRECTED at this pass (1:19 → 1:18, 2:18 → 2:17):
timestamps = 10 s intro card + cumulative analytic segment durations
68.71 / 59.06 / 62.41 / 62.30 (fitted take ÷ 0.92 + TAIL_PAD),
boundaries 1:18 / 2:17 / 3:20. All 8 Studio subtitle tracks prepared:
EN (hlog.en.studio.srt, 73 cues, from make_subtitles.py) plus fr 64 ·
es 65 · it 65 · pt-br 62 · pt-pt 61 · zh 55 · pa 59 generated from the
plain SRTs by the +10 s intro-card shift (verified to reproduce the EN
Studio file exactly). No Hindi track (owner's call, still open).
Thumbnail + reel cover verified against the NEW Episode 17 card
(chartreuse, hue 40.1°): publishing/assets/ep17-youtube-thumbnail.png +
ep17-reel-cover-introcard.png. Mac finals (269.50 s, built Dec 6, 2026)
are the staging upload copies. Feed launch Wed Feb 10, 2027.

## Dec 6, 2026 — STAGED UNLISTED on YouTube

Staged from the Dec 6, 2026 launch package as https://youtu.be/8qldg_AiIGg (Unlisted). Full package verified at staging: title "What is HLOG?", description with chapters verbatim (0:00 Intro / 0:10 The other transfer function / 1:18 The hybrid curve / 2:17 Scene-referred, no metadata / 3:20 Two siblings, two problems, Previous → Ep16 https://youtu.be/slYesTnS97k), 15 tags (core set + hlg, hybrid log-gamma, broadcast hdr, bbc, nhk), custom thumbnail `publishing/assets/ep17-youtube-thumbnail.png`, category Science & Technology, audience Not made for kids, AI disclosure Yes, end screen → series playlist PLWO5bX6m1JgA. All 8 subtitle tracks published and verified in the watch-page CC menu with PLAIN "French" and PLAIN "Spanish" labels (Portuguese SPLIT into pt-BR + pt-PT; no Hindi track — owner's call, still open). NOT added to the playlist — it joins at the publish flip, with the Ep16 description/end-screen chain edits. Feed launch Wed Feb 10, 2027.

## Dec 6, 2026 — Folder renamed

Folder renamed ep18-hlog → ep17-hlog so the folder slug matches the episode number (Ep17), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.

## Dec 7, 2026 — HDR fact-check fix (owner-approved) + capitalization sweep

Source: files/doc-review/hdr-block-fact-check-2026-12-07.md;
owner decision Dec 7, 2026: fix the wrong line and all 7
imprecise ones. This episode carries 1 of the 8 fixes, applied
by single-sentence splice (Rueful Umbrella, speech-RMS level
match, ASR word-edge cuts, pauses preserved, 5 ms crossfades;
pre-fix take kept as audio-umbrella/beat2-pre-fact-check.bak.mp3):

1. Beat 2 (IMPRECISE) — OLD: "And because the dark half is
   literally the S D R curve, an S D R display does not need to
   understand any of this: it reads the signal as an ordinary
   picture, highlights and all, rolled off by the log segment
   instead of clipped." NEW: "And because the dark half follows
   the same kind of gamma curve S D R cameras have always used,
   an S D R display that understands the Rec. twenty twenty
   container can still show a watchable picture: it reads the
   signal as an ordinary picture, with the highlights compressed
   by the log segment instead of clipped." Gain 0.971; take
   53.88 → 58.17 s. ASR similarity 1.000; built seg2 verified.

script.md, panels.py (NARR) and make_subtitles.py updated,
every other sentence byte-identical; timings.json regenerated;
subtitles regenerated in all 8 languages (en 76 · fr 66 ·
es 66 · it 66 · pt-br 64 · pt-pt 63 · zh 56 · pa 59
cues) with Studio SRTs. Segments (VM test build): 68.75 /
63.81 / 62.44 / 62.31 s; chapters: beats 3–4 now start
2:22 / 3:25; corrected finals ≈ 274.2 s. The staged upload
https://youtu.be/8qldg_AiIGg carries the OLD line and is
replaced after the owner's clean rebuild.

CAPITALIZATION (Context.md standard 17): headers to Title Case
("The Other Transfer Function", "The Hybrid Curve",
"Scene-Referred, No Metadata", "Two Siblings, Two Problems");
sentence-style annotations capitalized ("A colorist fixes the
scale", "Gamma where SDR lives", "Log where the HDR headroom
is", "Neither curve is the better one — each fits its pipe",
…); noun-phrase labels to Title Case ("Live Camera", "Grading
Suite", "Stadium Screen", "Older SDR Set", "Finished Film",
"System Gamma", "Scene Light (Relative)", …). Formula labels
("signal > 0.5:") untouched. All four beats' clips re-rendered.

## Dec 28, 2026 — HDR cinematic redo (owner order, HDR section)

Full cinematic visual redo per files/doc-review/hdr-cinematic-
redo-design-2026-12-28.md ("Ep17 — hlog"). ONLY make_clips.py
changed; narration, audio, subtitles, timings and cards untouched.
All on-screen text wording/capitalization identical to the previous
build (incl. the owner's "HLOG" title spelling). Plates copied into
clips/: plate-stadium.mp4 + plate-tvroom.mp4 (from
files/assets-plates/hdr-cinematic-2026-12-28/) and plate-suite.mp4
(from episodes/hdr-color-data/clips/). PlateReader idiom copied
from hdr-color-data (plates ping-pong, no loop join). Text
discipline per text-fix-patterns-2026-12-27.md: M1 hdr_gate() on
every beat-start headline/top-zone line, M2 end-gated closing band
line (beat 4), M3 measured chip/headline clearances (label strips,
right-aligned "10,000 nits", moved OOTF dials), M5 bottom zone
single owner, M6 shrink-to-fit _chip.

Per beat — plate + composite built:
- Beat 1 (Broadcast): plate-stadium full frame — one signal from
  the floodlights fanning to four composited screens at the frame
  edges (HDR television / Older SDR Set / Stadium Screen / phone),
  each showing the same stadium plate with the same waveform;
  constraint stamps as named ("live", "One Signal", "No grading
  pass", "No metadata worth trusting", "SDR sets still watching");
  greyed PQ ruler inset at the bottom ("PQ — mastered content /
  The Other Problem"). On-screen: Hybrid Log-Gamma (HLG);
  BBC + NHK; ITU-R BT.2100.
- Beat 2 (Hybrid curve): plate-tvroom — the HLG curve draws in two
  strokes on a feathered in-scene panel (gamma segment, knee at
  signal 0.5, log segment, doubling markers, piecewise definition
  panel at the side); from the SDR sentence the plate's own TV
  shows the SDR reading of the stadium plate (its pixels re-graded:
  gamma reading, highlights hard-clipped) while the SDR inset's
  highlight rolls off along the log segment instead of clipping.
- Beat 3 (Scene-referred): plate-tvroom reworked — two composited
  display panels (500-nit / 2,000-nit classes) showing the same
  stadium scene re-graded to different heights with the signal bar
  stretched per panel; an OOTF block with system-gamma dial inside
  each display (dial higher on the brighter panel); metadata
  envelope fills on the ghosted PQ path while the HLG path's slot
  stays empty, stamped "No metadata".
- Beat 4 (Siblings): split screen — left plate-suite (PQ: grading
  suite, finished film + metadata envelope, absolute ruler
  0 / 92 / 10,000 nits, one display tone mapping down), right
  plate-stadium (HLG: live camera, one feed, the same scene landing
  in HDR on one screen and as an ordinary SDR-graded picture on the
  other); the hybrid mini-curve sits under the HLG pipeline.

Build: Mac over SSH, ~/build-hdr-ep17.sh (waited for the optics
floor + the shared .hdr-build-lock; ffmpeg-full first in PATH;
stale beat clips removed first). First join failed on a stale-file
trap — out/ still held the Dec 20 ep17-hlog-episode-* plains beside
the new hlog-episode-* plains ("expected exactly 1 plain cut");
the stale pair was moved to out/stale-ep17-2026-12-28/ and
join_umbrella.py re-run under the lock: JOIN DONE. Canonical
results verified by ffprobe: landscape with-intro-outro
274.166667 s (target 274.167 ± 0.05), portrait 274.233333 s
(target 274.233 ± 0.05), 8 subtitle streams each. Intro/outro card
frames match the previous master at PSNR ≈ 49.3 dB (cards
unchanged; difference is encode generation only). Dense proof
frames (every beat start local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s,
band-line successor anchors −0.3/0/+0.3/+0.7 s around beat 4's
closing line, settled frames of every scene) in
files/hidden_files/hdr-cinematic-backup-2026-12-28/proof/hlog/ —
read and verified: pill window clean in every beat, closing line
single-owner, no chip/headline collisions, photographic register
throughout. Pre-redo masters + sources backed up at
files/hidden_files/hdr-cinematic-backup-2026-12-28/hlog/
(untouched). Staging package:
files/publishing/staging/hdr-section/ep17-hlog/ (new landscape
master, thumbnail.png = intro-card settled frame, description.txt
with Ep16/Ep18 chain URLs, subtitles/ copied unchanged).
NOT published — YouTube untouched, per the redo brief.
