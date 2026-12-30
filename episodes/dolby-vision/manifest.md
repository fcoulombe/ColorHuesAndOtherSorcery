# Episode 19 — What is Dolby Vision? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 19**. Closes the owner's Dec 3, 2026 HDR arc
("an episode to take apart pq, then log, then dolby vision"), after
Episode 17 (What is PQ?) and Episode 18 (What is HLOG?), before the
RGBM and BC6H pair (Episodes 20–21). 29-episode order, Dec 4, 2026.
Card hue follows the DISPLAY number: hue(19) = 315.1° (golden-angle
table in build-tools/make_intro_cards.py).

STATUS (Dec 4, 2026): BUILD-READY, VM-verified short of the finals.
Per the owner's Dec 4 steering, NO final encode was run on the VM:
the deliverable finals come from the owner's clean Mac rebuild —
`python3 clean_all.py ep19-dolby-vision` then the PATH-prefixed
`build_all.py ep19-dolby-vision`. Everything the Mac build needs is
in this folder and verified as listed below; `out/` is intentionally
empty.

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep19-dolby-vision-script-draft-2026-12-03.md),
609 words, 4 beats (1 PQ, plus intent · 2 Trims · 3 The open rival ·
4 A product, not just a format; 8/9/10/10 sentences), with the TWO
mandatory spoken-reference fixes in the DEVIATIONS section below
and no other wording changes. "P Q", "H D R", "H D R ten" and
"H D R ten plus" are letter-spaced / spelled in the TTS text;
DISPLAY carries PQ / HDR / HDR10 / HDR10+ / ST 2084 / Dolby Vision
via panels.DISPLAY replacements. Content anchors: PQ (ST 2084)
base at 12-bit; per-scene dynamic metadata/trims vs HDR10's static
metadata (ST 2086 / MaxCLL / MaxFALL); dual-layer heritage →
single-layer delivery today; HDR10+ (SMPTE ST 2094-40) as the open
rival, one neutral paragraph; certification/licensing as the
product layer. Factual anchors are in source.md.

## DEVIATIONS from the draft (all mandated, Dec 4, 2026)
(a) Beat 1 narration — the draft predates the final renumbering and
    pointed at the HDR episode's 2014 first-to-market material by a
    stale number (HDR is now Episode 15):
    BEFORE: "Dolby Vision came first — Episode Twelve told that story: launched in twenty fourteen, the first H D R format on the market."
    AFTER:  "Dolby Vision came first — the H D R episode told that story: launched in twenty fourteen, the first H D R format on the market."
(b) Beat 3 narration — same stale reference for the HDR10+
    introduction (also Episode 15's material):
    BEFORE: "H D R ten plus — met briefly back in Episode Twelve — does a similar job on the same P Q base"
    AFTER:  "H D R ten plus — met briefly back in the H D R episode — does a similar job on the same P Q base"
(c) Visual notes — the draft cited the PQ-curve block
    inconsistently (beat 1's note "from Episode 16", beat 4's "from
    Episode 15"; PQ is Episode 17). Reconciled in production: the
    block is Episode 17's PQ material, labelled on screen
    "ST 2084 — PQ" exactly as the note itself prescribes, and NO
    episode number is printed on screen anywhere (series rule).
    The same fixed references (the HDR episode, never "Episode
    Twelve") are carried in every translated script and subtitle
    track; a grep over script.md / panels.py / make_subtitles.py and
    all script.<lang>.md files confirms no stale "Episode Twelve"
    reference remains in any narration text (the string survives
    only in this manifest's and the script/source headers'
    before/after record of the fix itself).
No other narration changes.

## Inputs
- `script.md` — narration per beat (with fixes (a)/(b) applied);
  `panels.py` carries the same text as NARR (TTS form) and DISPLAY
  (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 59.00 / 69.96 /
  66.96 / 48.84 s; fitted (atempo 0.92) 64.13 / 76.04 / 72.78 /
  53.09 s (148 / 135 / 137 / 136 wpm fitted — no dragged or
  false-start takes; ASR transcripts match the FIXED script,
  including "the HDR episode told that story" in beat 1 and "met
  briefly back in the HDR episode" in beat 3).
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length; rendered + frame-verified on the VM Dec 4, 2026): beat 1
  — the layer stack: the PQ curve block (ST 2084 — open standard)
  as base layer with a 12-bit badge, an enhancement-layer slab
  sliding in on top (dual-layer heritage) then dissolving away,
  leaving the single PQ layer plus a slim metadata envelope
  ("authored shot by shot" / "the intent"). Beat 2 — a film strip
  of scenes under ONE static HDR10 card (ST 2086 · MaxCLL ·
  MaxFALL) while a television guesses (dashed, wobbling curve);
  the strip re-runs with a trim card clipped to EACH scene,
  authored at a colorist's desk block, and the television reads
  the card for its "1,000-nit class" badge and redraws its curve to
  follow. Beat 3 — two parallel pipelines from one shared master:
  Dolby Vision path with a "licensed" stamp, HDR10+ path with an
  "open — royalty-free" stamp (SMPTE ST 2094-40 on screen), both
  running scene-by-scene metadata cards into two televisions
  showing near-identical pictures under a "same master" tag;
  neither path is highlighted over the other; badges-on-the-box
  strip (Dolby Vision only / HDR10+ only / both) closes the beat.
  Beat 4 — a chain of five blocks (authoring tools, mastering
  display, encoder, decoder, display) with a "certified" stamp and
  check landing on each link in narration order and a licence tag
  hanging from the chain; the closing shot splits: the bare PQ
  curve alone ("a standard — free to use") vs the same curve
  inside the full certified chain ("a product").
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache
  /tmp/ep19-dolby-vision-asr-cache). Patch vs the stock file:
  _expand_number handles 2000-series years ("2014" → ["twenty",
  "fourteen"]) and any other ≥1000 number digit-by-digit, which
  otherwise crashed the alignment on this episode's ASR stream.
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 75, fr 73, es 72, it 70, pt-br 65, pt-pt 66,
  zh 60, pa 65), all sentence-aligned 1:1 with the English
  (8/9/10/10 sentences per beat), tiling the plain's 266.88 s
  exactly. Translated scripts script.<lang>.md exist for
  fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header; Spanish neutral
  tú, no voseo; pt-BR and pt-PT genuinely distinct). NO Hindi
  track (Ep9/Ep17 precedent; Hindi is the owner's separate call).
  Translated DUBS were not recorded (separate later step,
  series-wide).
- Intro/outro cards at hue 315.1° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first; frame-verified in both orientations).
- TAIL_PAD = {1: 0.16, 2: 0.38, 3: 0.30} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.57 / 0.35 / 0.43 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep9/Ep17) — never bare
  digital silence.

## Audio-chain fixes inherited from Ep9/Ep17's build_umbrella.py
Kept exactly as the model episodes: loudnorm PTS fix
(`apad,atrim,apad=whole_dur` — sample-exact segment narration),
graph-trimmed streams with 0.3 s of mux headroom (no dropped AAC
tail frames), portrait audio led by `aresample=48000:async=1` +
asetpts rebase, and plains assembled by DECODING (assemble_plain —
never stream-copy concat). The compressor + measured loudnorm +
residual-trim chain targets −16 LUFS / TP −1.5.

## Dec 4, 2026 — production + VM verification (build-ready)

Timeline (fitted, from timings.json + TAIL_PAD): segments 64.29 /
76.42 / 73.08 / 53.09 s; expected plain 266.88 s both orientations;
expected with-intro-outro final ≈ 283.9 s (10.00 s card + plain +
1.0 s end hold + 6.01 s outro). Chapters: 0:10 PQ, plus intent /
1:14 Trims / 2:30 The open rival / 3:43 A product, not just a
format (chapters.md).

Encode chain proven on the REAL segments (per the owner's
no-VM-finals steering, the full build_umbrella.py segment/plain
build was run on the VM as the proof, measured, and `out/` then
cleared back to empty): landscape segments 64.37 / 76.50 / 73.12 /
53.12 s, portrait segments 64.30 / 76.43 / 73.10 / 53.10 s (fitted
targets 64.29 / 76.42 / 73.08 / 53.09 — frame/mux rounding only);
plains 266.93 s landscape / 266.94 s portrait (timeline-derived
expectation 266.88 s). Beat 1's landscape segment: h264 + AAC
stereo 48 kHz, integrated loudness −16.01 LUFS (TP −3.40 dBTP);
the plains measure −16.01 LUFS landscape / −16.03 LUFS portrait.
Test join (intro card + beat-1 segment, stream copy, in /tmp)
embedded exactly 8 mov_text subtitle streams via
join_umbrella.embed_subs (eng first/default, spa, fra, ita, pan,
por ×2, zho). Frame-verified from the RENDERED clips and the built
segments, both orientations: beat 1 layer stack (enhancement slab
over the ST 2084 base, dissolve to single layer + metadata
envelope, 12-bit badge), beat 2 static card + guessing TV then
per-scene trim cards + following TV (badge "1,000-nit class"
legible), beat 3 twin pipelines equally lit with licensed /
open—royalty-free stamps and the badges strip, beat 4 certified
chain + licence tag and the closing standard-vs-product split;
portrait persistent banners ("PQ, plus intent", "The open rival")
centred inside the x 72..648 safe zone, burned captions in the
MarginV 330 zone clear of the content band; intro/outro cards at
hue 315.1°. Three clip defects were caught by frame inspection and
fixed at the source during production: an alpha-composite bug that
blacked out beat 1's enhancement-layer window, beat 2's clipped
display-class badge + overflowing static-card line, beat 3's
bottom-band collisions (stamp / ownership line / badges), and
in-clip titles overlapping the build's topic headers in beats 1/2/4
(titles now fade in after the header leaves; the beat-2 static card
moved clear). NOT LAUNCHED — launch is the owner's call. The
owner's Mac rebuild owns the deliverable finals:
`python3 clean_all.py ep19-dolby-vision` then the PATH-prefixed
`build_all.py ep19-dolby-vision`. Mac sync: script.md was written
to the Mac by device files.write on Dec 4, 2026 and byte-verified
(5,060 B, read-back size matches — the Mac was online); the
remaining inputs flush via the dashboard cron / the owner's
rebuild.

## Dec 6, 2026 — renumbered: Episode 19 → Episode 18 (swapchain move)

Owner decision (Dec 6, 2026): VK_EXT_swapchain_colorspace moves from
Episode 16 to Episode 19; this episode becomes **Episode 18**. Folder
slug unchanged. Intro + outro cards regenerated at the new golden-angle
hue 177.6° (was 315.1°); card frames verified on the VM (title "What is
Dolby Vision?", azure identity). Finals are NOT re-joined on the VM —
the owner's Mac build (plain `build_all.py ep19-dolby-vision`, no clean
needed: cards feed only the join) produces them. Reference audit: this
episode's references are by name only ("the H D R episode", "the P Q
episode") — unaffected by the renumber.

## Dec 6, 2026 — launch package prepared (staging to follow)

Checklist instance created in publishing/publishing-checklist.md (mirrors
the Ep15 instance): title "What is Dolby Vision?", description with
chapters and Previous → Ep17 (URL placeholder, filled in at staging),
tags = core + dolby vision, dynamic metadata, hdr10+, hdr, tone
mapping, Facebook caption in the settled format (Ep17 Reel URL
placeholder pending the Feb 17, 2027 feed launch). chapters.md VERIFIED
unchanged at this pass: timestamps = 10 s intro card + cumulative
analytic segment durations 64.29 / 76.42 / 73.08 / 53.09 (fitted take ÷
0.92 + TAIL_PAD), boundaries 1:14 / 2:30 / 3:43. All 8 Studio subtitle
tracks prepared: EN (dolby-vision.en.studio.srt, 75 cues, from
make_subtitles.py) plus fr 73 · es 72 · it 70 · pt-br 65 · pt-pt 66 ·
zh 60 · pa 65 generated from the plain SRTs by the +10 s intro-card
shift (verified to reproduce the EN Studio file exactly). No Hindi
track (owner's call, still open). Thumbnail + reel cover verified
against the NEW Episode 18 card (azure, hue 177.6°):
publishing/assets/ep18-youtube-thumbnail.png +
ep18-reel-cover-introcard.png. Mac finals (283.93 s, built Dec 6, 2026)
are the staging upload copies. Feed launch Wed Feb 17, 2027.

## Dec 6, 2026 — STAGED UNLISTED on YouTube

Staged from the Dec 6, 2026 launch package as https://youtu.be/nYvyz2gLxtU (Unlisted). Full package verified at staging: title "What is Dolby Vision?", description with chapters verbatim (0:00 Intro / 0:10 PQ, plus intent / 1:14 Trims / 2:30 The open rival / 3:43 A product, not just a format, Previous → Ep17 https://youtu.be/8qldg_AiIGg), 15 tags (core set + dolby vision, dynamic metadata, hdr10+, hdr, tone mapping), custom thumbnail `publishing/assets/ep18-youtube-thumbnail.png`, category Science & Technology, audience Not made for kids, AI disclosure Yes, end screen → series playlist PLWO5bX6m1JgA. All 8 subtitle tracks published and verified in the watch-page CC menu with PLAIN "French" and PLAIN "Spanish" labels (Portuguese SPLIT into pt-BR + pt-PT; no Hindi track — owner's call, still open). NOT added to the playlist — it joins at the publish flip, with the Ep17 description/end-screen chain edits. Feed launch Wed Feb 17, 2027.

## Dec 6, 2026 — RENUMBERED to Episode 19 (HDR10/HDR10+ insertion)

Owner decision Dec 6, 2026: a NEW Episode 18, "What is HDR10 and
HDR10+?" (folder ep18-hdr10-hdr10plus), was inserted immediately
BEFORE this episode. Dolby Vision: Ep18 → Ep19 (it had become 18
only hours earlier in the swapchain move). Series is now 30
episodes. Folder slug unchanged.

Cards: intro/outro regenerated at the new hue 315.1° (was 177.6°)
and verified from rendered frames ("What is Dolby Vision?", rose).
Publishing assets re-mapped by number: this episode's assets now
live at publishing/assets/ep19-youtube-thumbnail.png +
ep19-reel-cover-introcard.png (regenerated from the new cards);
the ep18-* assets now belong to the new HDR10+ episode. Finals
NOT rebuilt on the VM — the owner's Mac re-join (plain build_all;
the new cards feed only the join) produces the corrected finals.

STAGING SUPERSEDED-PENDING: the Dec 6, 2026 Unlisted staging
https://youtu.be/nYvyz2gLxtU carries the old "Episode 18"
description (with a Previous line to HLOG) and the old-hue
(177.6°) card/thumbnail. It is NOT deleted and must NOT be
published as-is; it gets re-staged from the rebuilt finals with
the corrected Ep19 package in publishing-checklist.md (Previous →
the new Ep18, URL filled in when Ep18 stages). Feed launch moved
to Wed Feb 24, 2027.

Reference audit (flagged, NOT rewritten): beat 3 — "H D R ten
plus — met briefly back in the H D R episode — does a similar
job on the same P Q base" — HDR10+ now gets the full episode
immediately before this one, so "met briefly" is wrong; flagged
to the owner Dec 6, 2026, his word required before any rewrite
(the line stands in script.md, panels.py and all 7 subtitle
languages). Beat 1's by-name references ("the H D R episode",
"the P Q episode") checked and still correct.

## Dec 6, 2026 — beat-3 cross-reference FIXED (owner-approved)

The owner approved the proposed fix ("Fix the Dolby Vision line as
proposed", Dec 6, 2026), resolving the insertion audit flag above.
Beat 3 now reads "H D R ten plus — last episode's subject — does a
similar job on the same P Q base: dynamic metadata, scene by scene,
authored in much the same way." Applied in script.md, panels.py
NARR (DISPLAY derives: "HDR10+ — last episode's subject — ..."),
and make_subtitles.py's lists in all 7 languages (fr "le sujet de
l'épisode précédent", es "el tema del episodio anterior", it "il
soggetto dell'episodio precedente", pt-br/pt-pt "o assunto do
episódio anterior", zh "上一集的主角", pa "ਪਿਛਲੇ ਐਪੀਸੋਡ ਦਾ ਵਿਸ਼ਾ");
per-language per-beat sentence counts unchanged ([8, 9, 10, 10]).
AUDIO: single-sentence splice per the Dec 1, 2026 Ep15 precedent —
the changed sentence alone re-recorded with Rueful Umbrella
(avocado_v2:vd2_somber_umbrella), level-matched to the take by
speech RMS (gain 0.849), cut at the old sentence's ASR word edges
(faster-whisper: 6.760–19.280 s; both surrounding pauses preserved
whole, 5 ms crossfades at the joins). Old take preserved as
audio-umbrella/beat3-pre-hdr10-insert.bak.mp3. Take delta −2.03 s
(66.96 → 64.93 s). ASR QC (faster-whisper small): full-take and
built-segment transcriptions match the new script, neighbours
intact, no repeats, no false starts. timings.json regenerated
(beat-3 fitted speech 72.348 → 70.152 s); VM test build
(build_umbrella.py, no finals): segments 64.37 / 76.50 / 70.91 /
53.12 s — beat 3 −2.20 s fitted; plains 264.73 s. Subtitles
regenerated via make_subtitles.py (en 75 · fr 73 · es 72 · it 70 ·
pt-br 65 · pt-pt 66 · zh 60 · pa 64; pa −1 cue from chunking of
the shorter new sentence) and the 7 translated Studio SRTs
re-derived as embedded + 10 s (the EN studio file's verified
transform). chapters.md + the checklist instance corrected:
beat 4 now starts 3:41 (was 3:43). The re-stage package in
publishing-checklist.md already carries the corrected wording;
the owner's clean rebuild (clean_all + build_all
ep19-dolby-vision — clean mandatory, take changed) produces the
finals at ≈281.7 s with the new Ep19 cards (hue 315.1°) feeding
the same build.

## Dec 7, 2026 — HDR fact-check fixes (owner-approved) + capitalization sweep

Source: files/doc-review/hdr-block-fact-check-2026-12-07.md;
owner decision Dec 7, 2026: fix the wrong line and all 7
imprecise ones. This episode carries 2 of the 8 fixes, applied
by single-sentence splices (Rueful Umbrella, speech-RMS level
match, ASR word-edge cuts, pauses preserved, 5 ms crossfades;
pre-fix takes kept as audio-umbrella/beatN-pre-fact-check.bak.mp3):

1. Beat 1 (WRONG — the audit's only wrong line) — OLD: "Its
   heritage is dual-layer: early profiles carried a base layer
   that any H D R ten display could show, plus an enhancement
   layer that rebuilt the full-quality picture on top." NEW:
   "Its heritage is dual-layer: the first profiles paired a
   base layer an ordinary S D R display could show with an
   enhancement layer that rebuilt the full-quality picture on
   top — and on Ultra H D Blu-ray, that base layer is H D R
   ten itself." (Early dual-layer profiles 0/2/4 had SDR bases;
   the HDR10 base is Profile 7 / UHD Blu-ray.) Gain 0.920;
   take 59.00 → 64.41 s; ASR similarity 0.994; built seg1
   verified.
2. Beat 3 (IMPRECISE) — OLD ending: "…dynamic metadata, scene
   by scene, authored in much the same way." NEW: "H D R ten
   plus — last episode's subject — does a similar job on the
   same P Q base: dynamic metadata, scene by scene — but where
   Dolby's trims are authored by the colorist, H D R ten plus
   metadata is measured from the picture itself: scene
   statistics and tone-curve parameters, generated at
   mastering." Gain 0.789; take 64.93 → 75.14 s; ASR
   similarity 0.990; built seg3 verified.

script.md, panels.py (NARR) and make_subtitles.py updated,
every other sentence byte-identical; timings.json regenerated;
subtitles regenerated in all 8 languages (en 81 · fr 77 ·
es 76 · it 73 · pt-br 68 · pt-pt 69 · zh 64 · pa 67
cues) with Studio SRTs. Segments (VM test build): 70.18 /
76.50 / 82.01 / 53.12 s; chapters: beats 2–4 now start
1:20 / 2:36 / 3:58; corrected finals ≈ 298.7 s. The old
staging https://youtu.be/nYvyz2gLxtU is already superseded;
the corrected cut stages fresh after the owner's clean rebuild.

CAPITALIZATION (Context.md standard 17): headers to Title Case
("PQ, Plus Intent", "The Open Rival", "A Product, Not Just a
Format"); sentence-style annotations capitalized ("A licensed,
certified ecosystem — end to end", "Most delivery today: a
single layer of PQ", "The television follows the trims", …);
noun-phrase labels to Title Case ("Authoring Tools",
"Enhancement Layer", "Mastering Display", "Shot by Shot",
…). All four beats' clips re-rendered.

## Dec 28, 2026 — HDR cinematic redo (owner order, same day)

Full cinematic visual redo per files/doc-review/
hdr-cinematic-redo-design-2026-12-28.md ("Ep19 — dolby-vision").
Only `make_clips.py` changed (md5 313b2dc9cd51ee026dd968fdb8a81b01);
narration, audio, subtitles, timings and cards untouched —
the Mac-regenerated SRTs are byte-identical to the previous set
(all 16 md5-verified), and the new master's intro-card frame at
6.5 s is byte-identical to the previous master's (proof
intro_6.5.png vs intro_6.5_BACKUP.png, md5
200f74e18d1edc31a3b005a5e6e385fd). Plates copied into clips/:
plate-cinema / plate-candles / plate-tvroom (assets-plates/
hdr-cinematic-2026-12-28), plate-canyon / plate-suite
(hdr-color-data), plate-night (iso). PlateReader idiom from
hdr-color-data (ping-pong, no loop join); its frame cache stores
JPEG bytes instead of PIL images (six full RGB plate caches
OOM-killed a VM test render — same reader behaviour, ~10× less
memory). Text discipline per text-fix-patterns-2026-12-27.md:
M1 hdr_gate() on both beat-start headlines (beats 1 and 4; beat
2's dynamic headline and beat 3's elements all anchor after the
pill window), M6 shrink-to-fit on the TV badge ("1,000-nit
class") and the colorist-desk lines, measured M3/M4 clearances
unchanged from the previous build, bottom-zone lines backed by
the shared band plus per-line dark pills where they cross bright
plate areas (cinema screen, candle flames, the TV meadow).
On-screen wording/capitalization identical to the previous
build in every scene.

Per beat:
- Beat 1 (plate-cinema): layer stack in-scene over the theater —
  ST 2084 PQ base slab with 12-bit badge; enhancement slab
  slides in (dual-layer heritage), then dissolves; single PQ
  layer + metadata envelope remains. The plate's own grade
  shifts as each layer lands (flat → full → rich → authored
  brightness/saturation/contrast passes over the same pixels).
- Beat 2 (plate-candles + plate-suite inset): first pass — one
  static HDR10 card (ST 2086 · MaxCLL · MaxFALL) over a film
  strip of six candle-plate scene crops in one flat grade, TV
  panel guessing (dashed wobbling curve, flat candle thumbnail).
  Re-run — a trim card clipped to each scene, authored at a
  colorist's desk (plate-suite inset, lines shrink-to-fit the
  desk box); the TV reads its "1,000-nit class" card, its curve
  redraws solid, its thumbnail and each scene crop re-grade to
  its per-scene trim, and the full-frame candle plate re-grades
  flat → authored behind them.
- Beat 3 (plate-tvroom + plate-canyon): one shared master panel
  (canyon thumbnail) feeding two pipelines over the room's TV
  wall; Dolby path badged with the "licensed" stamp, HDR10+
  path with "Open — royalty-free" + SMPTE ST 2094-40; both run
  per-scene cards and arrive at two canyon panels graded
  near-identically (saturation 1.05 vs 1.04) — both paths
  equally lit, no winner. The bottom band is now pasted before
  the elements it backs (it previously sat in the draw order
  where it would have darkened the HDR10+ stamp).
- Beat 4 (plate-cinema; closing split plate-night /
  plate-cinema): five-block certified chain composited over
  the theater, certification stamp + check per link in
  narration order, licence tag hanging from the chain. Closing
  split: bare PQ curve panel over the night plate ("A standard
  — free to use") vs the same curve inside the full chain over
  the cinema plate ("a product").

Build: Mac over SSH, ~/build-hdr-ep19.sh (optics wait-loop +
.hdr-build-lock, ffmpeg-full first in PATH, stale beat clips
removed, plates kept), sources pushed byte-verified (make_clips
+ all six plates, md5 both sides). First run completed
make_clips / build_umbrella / make_subtitles, then
join_umbrella stopped on a stale Dec 20 plain in out/
(`ep19-dolby-vision-episode-landscape.mp4`, old ep19- slug
prefix, twin portrait plain likewise): the two stale plains
were moved aside to out/stale-ep19-prefix-2026-12-20/
(recoverable, not deleted) and the join alone re-ran under the
same lock (~/build-hdr-ep19-join.sh, JOIN DONE rc=0).
Finals: landscape with-intro-outro 298.700 s, portrait
298.733 s (canonical 298.70 / 298.733 ± 0.05), 8 subtitle
streams each; master md5s 94deb56eb004eb041a7e3e28390f46cd
(landscape) / ecf0c83960d9e4bae0c8c4881f944aac (portrait).
Dense proof frames (every beat start at local 0 / 0.3 / 1.5 /
2.6 / 2.75 / 2.9 / 3.2 / 3.8 s; beat-2 A[4]/A[5] anchors
−0.3 / 0 / +0.3 / +0.7 s; both beat-2 passes; beat-3 twin
panels settled; beat-4 split) in
files/hidden_files/hdr-cinematic-backup-2026-12-28/proof/
dolby-vision/ — read and verified: pill alone in the top zone
until 2.9 s at every beat start, headlines fully in at 3.8 s,
no band-line succession exists in this episode, all chips and
desk lines inside their boxes, both rival paths equally lit.
Staging package: files/publishing/staging/hdr-section/
ep19-dolby-vision/ (master, thumbnail.png = intro-card settled
frame at 6.5 s, description.txt with Ep18/Ep20 chain lines,
subtitles/ copied unchanged). NOT launched — publishing is
the owner's call.
