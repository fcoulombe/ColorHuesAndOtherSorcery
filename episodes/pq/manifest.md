# Episode 17 — What is PQ? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 17**. First of the owner's Dec 3, 2026 HDR
arc ("an episode to take apart pq, then log, then dolby vision"),
after Episode 15 (What is HDR?) and Episode 16 (What is
VK_EXT_swapchain_colorspace?), before HLOG (18) and Dolby Vision
(19). 29-episode order, Dec 4, 2026. Card hue follows the DISPLAY
number: hue(17) = 40.1° (golden-angle table in
build-tools/make_intro_cards.py).

STATUS (Dec 4, 2026): BUILD-READY, VM-verified short of the finals.
Per the owner's Dec 4 steering, NO final encode was run on the VM:
the deliverable finals come from the owner's clean Mac rebuild —
`python3 clean_all.py ep17-pq` then the PATH-prefixed
`build_all.py ep17-pq`. Everything the Mac build needs is in this
folder and verified as listed below; `out/` is intentionally empty.

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep17-pq-script-draft-2026-12-03.md), used
VERBATIM — no wording changes were needed in production (601 words,
4 beats: 1 An absolute curve · 2 Why "perceptual" · 3 The shape of
the function · 4 A delivery encoding, applied by hand; 10/9/9/9
sentences). "P Q" and "A P I" are letter-spaced in the TTS text;
DISPLAY carries PQ / API / SMPTE ST 2084 via panels.DISPLAY
replacements. PQ is an ABSOLUTE curve, 0–10,000 nits; the EOTF
constants live ON SCREEN only (beat 3's formula panel), never in
the spoken text. Factual anchors are in source.md (ST 2084 EOTF
constants m1 = 0.1593017578125, m2 = 78.84375, c1 = 0.8359375,
c2 = 18.8515625, c3 = 18.6875; the clips compute every on-screen
nit label from that EOTF: code 0.50 = 92.2 nits, 0.75 = 983 nits,
1.00 = 10,000 nits exactly).

ONE on-screen deviation from the draft's visual notes, for the
record: beat 3's marker reads "≈ 92 nits" where the draft note said
≈93 — the label is computed from the real ST 2084 EOTF (92.2 nits;
the draft's facts section rounded it to 92.6). The spoken text is
untouched ("near ninety nits"). Beat 1's computed ruler labels
(0 / 5.2 / 92 / 983 / 10,000 nits) come from the same function.

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 57.64 / 55.56 /
  53.84 / 58.48 s; fitted (atempo 0.92) 62.65 / 60.39 / 58.52 /
  63.57 s (144–151 wpm fitted — no dragged or false-start takes;
  ASR transcripts match the script).
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length; rendered + frame-verified on the VM Dec 4, 2026): beat 1
  — the code axis draws itself and locks into a ruler with computed
  luminance pins (0 / 5.2 / 92 / 983 / 10,000 nits), while a gamma
  inset's nit labels slide as its display-peak dial turns, then
  greys out; on-screen SMPTE ST 2084 / Perceptual Quantizer (PQ).
  Beat 2 — the Barten just-noticeable-difference curve across a log
  luminance axis with dark/bright grey pairs, then PQ code steps as
  equal-perceived-height blocks of growing luminance width beside a
  power-curve panel whose gradient bands and whose bit counter
  climbs to 15 while PQ stops at 10 ("10 bits of PQ ≈ 15 bits of
  power curve"). Beat 3 — the PQ EOTF draws itself on log-luminance
  axes over a ghosted power law; markers light in turn (0.50 →
  ≈92, 0.75 → ≈1,000, 1.00 → 10,000 nits), the last quarter shaded
  as highlight headroom, and the full formula + constants sit in a
  side panel (shown, never spoken). Beat 4 — mastering badges
  (1,000 / 4,000 / 10,000 nits) pin on, a display tone maps the
  4,000-nit master down to an 800-nit peak over the same ruler, a
  format list shows the PQ format / PQ sampler slots stamped
  "does not exist", and the pipeline (linear render → tone map →
  "PQ encode — by hand, in the shader") exits with the
  VK_COLOR_SPACE_HDR10_ST2084_EXT swapchain tag clipped on.
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache /tmp/ep17-pq-asr-cache).
  Patches vs the stock file: _expand_number handles "2084"
  (["twenty", "eighty", "four"]) and a trailing-dot ASR token
  ("2084."), which otherwise crashed the alignment.
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 72, fr 65, es 62, it 63, pt-br 61, pt-pt 60,
  zh 51, pa 61), all sentence-aligned 1:1 with the English
  (10/9/9/9 sentences per beat), tiling the plain's 245.99 s
  exactly. Translated scripts script.<lang>.md exist for
  fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header; Spanish neutral
  tú, no voseo; pt-BR and pt-PT genuinely distinct). NO Hindi
  track (Ep9/Ep13 precedent; Hindi is the owner's separate call).
  Translated DUBS were not recorded (separate later step,
  series-wide).
- Intro/outro cards at hue 40.1° via build-tools/make_intro_
  cards.py / make_outro_cards.py (label-free sting art; portrait
  card title-first; frame-verified in both orientations).
- TAIL_PAD = {1: 0.12, 2: 0.27, 3: 0.47} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.61 / 0.46 / 0.26 s, ASR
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

Timeline (fitted, from timings.json + TAIL_PAD): segments 62.77 /
60.66 / 58.99 / 63.57 s; expected plain 245.99 s both orientations;
expected with-intro-outro final ≈ 263.0 s (10.00 s card + plain +
1.0 s end hold + 6.01 s outro). Chapters: 0:10 An absolute curve /
1:13 Why perceptual / 2:13 The shape of the function / 3:12 A
delivery encoding (chapters.md).

Encode chain proven on ONE beat's real segment (per the owner's
no-VM-finals steering): beat 1's landscape segment built in /tmp
through build_umbrella.py's own functions and ffmpeg recipe —
62.84 s, h264 + AAC stereo 48 kHz, integrated loudness −16.00 LUFS
(TP −3.83 dBTP); its portrait segment (blurred pad + persistent
banner + burned captions) built the same way — 62.80 s. Fitted
narration alone also measures −16.00 LUFS. Test join (intro card +
test segment, stream copy) embedded exactly 8 mov_text subtitle
streams via join_umbrella.embed_subs (eng first/default, spa, fra,
ita, pan, por ×2, zho). Frame-verified from the RENDERED clips and
test segments, both orientations: beat 1 ruler + gamma inset,
beat 2 Barten curve + grey pairs + steps/power panel, beat 3 EOTF
+ formula panel + markers + headroom, beat 4 badges/tone map +
format list + pipeline + swapchain tag; portrait persistent
banners inside the x 72..648 safe zone, burned captions in the
MarginV 330 zone clear of the content band; intro/outro cards at
hue 40.1°. NOT LAUNCHED — launch is the owner's call. The owner's
Mac rebuild owns the deliverable finals:
`python3 clean_all.py ep17-pq` then the PATH-prefixed
`build_all.py ep17-pq`. Mac sync: script.md was written to the Mac
by device files.write on Dec 4, 2026 and byte-verified (4,437 B —
the Mac was online); the remaining inputs flush via the dashboard
cron / the owner's rebuild.

## Dec 6, 2026 — renumbered: Episode 17 → Episode 16 (swapchain move)

Owner decision (Dec 6, 2026): VK_EXT_swapchain_colorspace moves from
Episode 16 to Episode 19, after PQ / HLOG / Dolby Vision; this episode
becomes **Episode 16**. Folder slug unchanged (number is presentation).
Intro + outro cards regenerated at the new golden-angle hue 262.6°
(was 40.1°) with build-tools/make_intro_cards.py + make_outro_cards.py;
card frames verified on the VM (title "What is PQ?", violet identity).
Per the owner's standing Mac-build workflow, the finals are NOT
re-joined on the VM — the owner's Mac build (plain `build_all.py
ep17-pq`, no clean needed: cards feed only the join) produces the
re-joined finals at the new hue. Reference audit for the move FLAGGED
two lines in this episode (owner's call, NOT rewritten): beat 1's
"Two episodes back, P Q got a paragraph." (PQ's paragraph is in
Episode 15 — now ONE episode back) and the closing beat's "The
swapchain color space from the last episode only labels the result."
(the swapchain episode is now Episode 19, AFTER this one). Both lines
also stand in all 7 subtitle languages in make_subtitles.py.

## Dec 6, 2026 — the two flagged cross-references FIXED (owner-approved)

The owner approved the proposed fixes ("Fix the five lines as
proposed", Dec 6, 2026), resolving the swapchain-move audit flags
above. Beat 1 now opens "One episode back, P Q got a paragraph. This
one takes it apart." and the closing beat reads "The swapchain color
space, when we get to it, only labels the result." Applied in
script.md, panels.py NARR (DISPLAY derives), and make_subtitles.py's
lists in all 7 languages. AUDIO: single-sentence splices per the
Dec 1, 2026 Ep15 precedent — each changed sentence re-recorded alone
with Rueful Umbrella (avocado_v2:vd2_somber_umbrella), level-matched
to the take by speech RMS (gains 1.081 / 0.820), cut at the old
sentence's ASR word edges (faster-whisper word timestamps; pauses
preserved whole, 5 ms crossfades at the joins). Old takes preserved
as audio-umbrella/beat{1,4}-pre-swapchain-move.bak.mp3. Take deltas:
beat 1 +0.12 s, beat 4 +0.23 s. ASR QC (faster-whisper small):
full-take transcriptions match the new script, no repeats, no false
starts, joins clean. timings.json regenerated; VM test segments
rebuilt (62.93 / 60.69 / 59.09 / 63.91 s; the plain build_umbrella.py
OOMs the shared cell at the xfade loop, so the VM run used a
memory-trimmed loop variant producing content-identical segments —
production build_umbrella.py untouched). Subtitles regenerated via
make_subtitles.py (en 72 · fr 65 · es 63 · it 63 · pt-br 61 ·
pt-pt 60 · zh 51 · pa 61; es +1 cue from chunking of the new beat-4
sentence). Segment-level ASR confirms both lines in the built
segments. Owner rebuild: clean_all + build_all ep17-pq (clean
mandatory — takes/captions changed).

## Dec 6, 2026 — launch package prepared (staging to follow)

Checklist instance created in publishing/publishing-checklist.md (mirrors
the Ep15 instance): title "What is PQ?", description with chapters and
Previous → Ep15 (https://youtu.be/XPagwMi7E6A), tags = core + pq,
perceptual quantizer, st 2084, hdr, ultra hd, Facebook caption in the
settled format (Ep15 Reel URL placeholder pending the Feb 3, 2027 feed
launch). chapters.md CORRECTED at this pass (1:13 → 1:12): timestamps =
10 s intro card + cumulative analytic segment durations 62.90 / 60.66 /
58.99 / 63.82 (fitted take ÷ 0.92 + TAIL_PAD — the build's own
derivation; the Mac build's plain measured 246.38 s vs analytic
246.37 s), boundaries 1:12 / 2:13 / 3:12. All 8 Studio subtitle tracks
prepared: EN (pq.en.studio.srt, 72 cues, from make_subtitles.py) plus
fr 65 · es 63 · it 63 · pt-br 61 · pt-pt 60 · zh 51 · pa 61 generated
from the plain SRTs by the +10 s intro-card shift (the shift verified
to reproduce the EN Studio file exactly). No Hindi track (owner's
call, still open). Thumbnail + reel cover verified against the NEW
Episode 16 card (violet, hue 262.6°): publishing/assets/
ep16-youtube-thumbnail.png + ep16-reel-cover-introcard.png. Mac finals
(263.40 / 263.43 s, clean build Dec 6, 2026, SUMMARY OK) are the
staging upload copies. Feed launch Wed Feb 3, 2027.

## Dec 6, 2026 — STAGED UNLISTED on YouTube

Staged from the Dec 6, 2026 launch package as https://youtu.be/slYesTnS97k (Unlisted). Full package verified at staging: title "What is PQ?", description with chapters verbatim (0:00 Intro / 0:10 An absolute curve / 1:12 Why perceptual / 2:13 The shape of the function / 3:12 A delivery encoding, Previous → Ep15 https://youtu.be/XPagwMi7E6A), 15 tags (core set + pq, perceptual quantizer, st 2084, hdr, ultra hd), custom thumbnail `publishing/assets/ep16-youtube-thumbnail.png`, category Science & Technology, audience Not made for kids, AI disclosure Yes, end screen → series playlist PLWO5bX6m1JgA. All 8 subtitle tracks published and verified in the watch-page CC menu with PLAIN "French" and PLAIN "Spanish" labels (Portuguese SPLIT into pt-BR + pt-PT; no Hindi track — owner's call, still open). NOT added to the playlist — it joins at the publish flip, with the Ep15 description/end-screen chain edits. Feed launch Wed Feb 3, 2027.

## Dec 6, 2026 — Folder renamed

Folder renamed ep17-pq → ep16-pq so the folder slug matches the episode number (Ep16), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.

## Dec 7, 2026 — HDR fact-check fix (owner-approved) + capitalization sweep

Source: files/doc-review/hdr-block-fact-check-2026-12-07.md;
owner decision Dec 7, 2026: fix the wrong line and all 7
imprecise ones. This episode carries 1 of the 8 fixes, applied
by single-sentence splice (Rueful Umbrella, speech-RMS level
match, ASR word-edge cuts, pauses preserved, 5 ms crossfades;
pre-fix take kept as audio-umbrella/beat4-pre-fact-check.bak.mp3):

1. Beat 4 (IMPRECISE) — OLD: "Content is mastered to a
   thousand, four thousand, or ten thousand nits, and those
   numbers travel with it." NEW: "Content is mastered to a
   thousand, four thousand, or ten thousand nits, and in
   formats like H D R ten those numbers travel with it as
   metadata." Gain 0.852; take 58.71 → 62.00 s. ASR similarity
   0.968 (Whisper renders "metadata" as "method" in the spliced
   take; the standalone recording reads "metadata" correctly
   and that exact audio was inserted); built seg4 carries the
   same audio.

script.md, panels.py (NARR) and make_subtitles.py updated,
every other sentence byte-identical; timings.json regenerated;
subtitles regenerated in all 8 languages (en 74 · fr 66 ·
es 63 · it 63 · pt-br 61 · pt-pt 60 · zh 52 · pa 61
cues) with Studio SRTs. Segments (VM test build): 62.93 /
60.69 / 59.09 / 67.42 s; NO chapter boundary moves (beat 4 is
last); corrected finals ≈ 267.0 s. The staged upload
https://youtu.be/slYesTnS97k carries the OLD line and is
replaced after the owner's clean rebuild.

CAPITALIZATION (Context.md standard 17): headers to Title Case
("An Absolute Curve", "Why Perceptual", "The Shape of the
Function", "A Delivery Encoding" — the chapter titles change
with them); sentence-style annotations capitalized ("The curve
is the eye, drawn as a function", "Display tone maps it down to
its own peak — 800 nits", "A delivery encoding — spent at the
boundary, and nowhere else", …); noun-phrase diagram labels to
Title Case ("Linear Render", "Tone Map", "Finished Frame",
"Power Curve", "Display Peak", "Code Value", "Highlight
Headroom", "Smallest Visible Step", …). All four beats'
clips re-rendered.

## Dec 28, 2026 — HDR cinematic redo (Ep16, owner order 14:06 EST)

RE-SKIN, NOT RE-DESIGN (owner directive 15:37 EST): every
demonstration of the previous build is preserved in substance —
same measured values, same comparisons, same on-screen wording —
re-expressed over photographic plates. Only `make_clips.py`
changed (md5 f3855dd5cf4d362e079f874fc3c64537, byte-verified on
the Mac). Narration, audio, subtitles, timings and cards
untouched: regenerated subtitle counts identical (en 74 · fr 66 ·
es 63 · it 63 · pt-br 61 · pt-pt 60 · zh 52 · pa 61) and the EN
SRT is byte-identical to the pre-build file; the new master's
intro-card frame at 5 s is pixel-identical to the previous
master's. Text discipline per doc-review/text-fix-patterns-
2026-12-27.md: M1 hdr_gate() on B4's beat-start headline and the
B2/B3 top-zone axis titles; M3 pin-label stagger in B1 (the
shortened ruler crowded five nit labels — 0.25/0.75 labels raised
one line with leader ticks) and the B1 scale-line clearance
(Absolute line set one size down, ink ending x≈645 vs scale lines
at x≥670); M6 shrink-to-fit in the B2 bit counter, B4 badges and
the shared _chip helper. M2/M5: this episode draws no successive
same-baseline band lines; each bottom caption owns a distinct
baseline, verified at the succession anchors.

Grade (owner art direction 15:38 EST — deep contrast and shine):
B1's window plate runs at full brightness (blown window against
the near-black room IS the absolute-scale subject); B2's night
plate is multiplied only to 0.68 under the plot — never crushed,
the threshold steps live in those shadows and the wet-street
speculars stay brilliant; B3's night plate runs full with the
feathered backing only; B4's suite runs full in the mastering
phase and at the 0.55 suite_base darken only for the diagram
phase.

Per beat:
- B1 Absolute — plate-window (ping-pong). The code axis draws
  and locks into the ruler beside/under the window, pins at the
  computed ST 2084 values (0 / 5.2 / 92 / 983 / 10,000 nits — the
  same labels as the previous build). Gamma inset: the SAME
  window plate re-graded with a 2.2 power curve at the sliding
  display peak (label computed from the peak, 23↔87+ nits across
  the swing in proof frames; dial as before), then greying out
  from sentence 9 while the PQ ruler holds.
- B2 Perceptual — plate-night. Barten JND curve, dark/bright grey
  pairs and the threshold headline as before, over the darkened
  plate with feathered backing. PQ step blocks (equal perceived
  height, growing luminance width, same nit labels) now lie over
  a real gradient strip sampled from the plate's wet-street
  reflection band (crop 250,420–1150,640, 1.5x gain re-grade):
  as each step lights, its strip segment snaps to that segment's
  own mean plate color. Power-curve panel: the same sampled
  strip quantized by the power curve — steps alternate
  wasted/banding, a band flashes red in the strip; bit counter
  ticks the power curve to 15 while PQ stops at 10 (all as
  before).
- B3 Shape — plate-night (SUBSTITUTION: plate-neon failed
  generation permanently at the 6-video cap; the confirmed
  fallback plate-night carries this beat too). PQ EOTF on log
  axes as an in-scene panel, ghost power law, formula +
  constants panel at the side (shown, never spoken — unchanged).
  Markers light in turn and the PLATE responds at each: 0.50
  (≈92 nits) — the plate's shadows lift (arr^0.72 blend); 0.75
  (≈1,000 nits) — the lamp glow blooms (blurred bright pass);
  1.00 (10,000 nits) — a radial flare on the plate's central
  street lamp. Last quarter of the code axis highlighted as
  Highlight Headroom, as before.
- B4 Delivery — plate-suite. The suite's monitor is covered by
  a composited display panel (the suite plate's camera pans, its
  monitor drifting ~x300–820, so a fixed bezel panel sized to
  cover it at every pan position carries the picture) showing
  plate-window; mastering badges 1,000 / 4,000 / 10,000 nits pin
  over the suite's dark right wall. The display tone-map is now
  visible in the picture itself: the monitor's window image
  re-grades (highlight roll-off, −30% settle) in step with the
  4,000→800-nit bar animation over the same ruler. Format list
  with the PQ slots stamped "Does not exist", pipeline chain
  (Linear Render → Tone Map → "PQ encode / By hand — in the
  shader" → Finished Frame) and the VK_COLOR_SPACE_HDR10_
  ST2084_EXT swapchain tag — all as before, over the suite
  darkened with the feathered backing.

Build: Mac over SSH, ~/build-hdr-ep16.sh (optics wait-loop +
.hdr-build-lock), ffmpeg-full first in PATH; stale beat clips
removed first. First pass failed ONLY at join_umbrella: stale
Dec 20 plains (ep16-pq-episode-landscape.mp4 /
ep16-pq-episode-portrait-native.mp4) sat in out/ beside the new
pq-* plains ("expected exactly 1 plain cut"); the two stale
files were moved to ~/pq-stale-plains-2026-12-28/ on the Mac
and join_umbrella.py was re-run alone under the lock
(~/build-hdr-ep16-join.sh) — JOIN DONE, exit 0. Clip durations
62.97 / 60.73 / 59.07 / 67.47 s (the design spec's numbers
exactly). Finals: landscape pq-episode-landscape-with-intro-
outro.mp4 = 267.000 s, portrait pq-episode-portrait-native-
with-intro-outro.mp4 = 267.000 s, each 1×h264 + 1×AAC + 8
mov_text subtitle streams (ffprobe-verified on the Mac and on
the VM copies; VM copies md5-identical to the Mac's:
33518324e5e4361ebf0b3746c92c3f3e / 87ea5955413d83d7e4262ae1f79db145).
Plate transfers used 250 KB chunks (the SSH proxy breaks larger
scp streams; every file md5-verified both sides: plate-window
410cd5ac…, plate-night f9c506f4…, plate-suite 68ecf059…).
Proof frames (72): files/hidden_files/hdr-cinematic-backup-
2026-12-28/proof/pq/ — dense beat-start series (local 0, 0.3,
1.5, 2.6, 2.75, 2.9, 3.2, 3.8 s), bottom-line succession anchors
(−0.3/0/+0.3/+0.7), B1's two gamma re-grades + greyed state,
B3's three marker moments, B4 tone-map/pipeline/tag, card
frames. Staging package: files/publishing/staging/hdr-section/
ep16-pq/ (master, thumbnail.png = intro card settled frame at
6.5 s, description.txt with Ep15/Ep17 links per the current
published URLs, subtitles/ copied unchanged). NOT uploaded
anywhere — publishing is the owner's call.
