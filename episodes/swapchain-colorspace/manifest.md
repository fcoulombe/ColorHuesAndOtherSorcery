# Episode 16 — What is VK_EXT_swapchain_colorspace? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Displayed as **Episode 16**. NEW material in the HDR arc: placed
immediately after Episode 15 (What is HDR?), per the 29-episode order
settled Dec 4, 2026. Card hue follows the DISPLAY number:
hue(16) = 262.6° (golden-angle table in build-tools/make_intro_cards.py).

## SOURCE note
Narration is the owner-approved script draft of Dec 3, 2026
(files/doc-review/ep16-swapchain-colorspace-script-draft-2026-12-03.md),
used VERBATIM — verified word-for-word against the draft in
production, no deviations (711 words, 4 beats: 1 A label, not a
conversion · 2 The menu of meanings · 3 The HDR signals · 4 The
negotiation; 12/12/9/11 sentences). Raw enum spellings are NOT read
aloud; panels.py carries NARR (TTS form) + DISPLAY (caption form —
HDR / PQ / HLG / sRGB / scRGB / BT.709 / BT.2020 / D65 / HDR10 /
ST 2084 / Display P3 / GPU / RGB via the _display replacement
chain). Factual anchors are in source.md (extension #105, ratified
rev. 5; base value VK_COLOR_SPACE_SRGB_NONLINEAR_KHR from
VK_KHR_surface; the extension's value list; format independent of
color space; alpha always read as linear).

## Inputs
- `script.md` — narration per beat; `panels.py` carries the same
  text as NARR (TTS form) and DISPLAY (caption form).
- `audio-umbrella/beat1..4.mp3` — Rueful Umbrella takes
  (avocado_v2:vd2_somber_umbrella), recorded Dec 4, 2026 via
  build-tools/umbrella_record.py. Raw durations 69.36 / 74.00 /
  65.80 / 64.84 s (150–162 wpm raw, 138–149 wpm after the atempo
  0.92 fit — no dragged or false-start takes); fitted 75.39 /
  80.44 / 71.52 / 70.48 s.
- `clips/beatN.mp4` — programmatic clips (make_clips.py, PIL +
  numpy + stdlib only, 30 fps true unique frames, full segment
  length): beat 1 — a finished swapchain image travels from an
  APPLICATION block to a PRESENTATION ENGINE / DISPLAY block with
  a declaration tag clipped to it, the display's interpretation
  dials (primaries / white point / transfer) turning as it arrives;
  the tag then enlarges into VkSurfaceFormatKHR's two halves
  (format — how the bits are stored | color space — what the
  values mean, unfolding into primaries / white point / transfer
  function); a conversion gear is greyed and crossed through; a
  closing inset mirrors the sRGB texture tag (input) against this
  tag (output). Beat 2 — a menu board of declaration tags sliding
  in group by group, each printed with its real enum spelling
  (SRGB_NONLINEAR marked "base Vulkan — the default"; the Display
  P3, extended sRGB, BT.709 pairs; BT.2020 linear; the Adobe RGB
  pair; PASS_THROUGH printed blank), the extended sRGB group
  stretching a value axis below 0 and above 1 (scRGB — floating
  point, no curve). Beat 3 — one finished frame; the
  HDR10_ST2084 tag, then the HDR10_HLG tag, clipped on in turn,
  the decoded picture re-rendering to match and the tag fields
  (BT.2020 primaries / D65 / ST 2084 — PQ, then HLG) lighting as
  named; a PROMISE stamp; the upstream pipeline (render in linear
  → tone map → encode PQ / HLG → scale to brightness) lighting
  step by step with the declaration STAMPED LAST; the failure
  case closes it (steps dark, tag "declared: PQ", washed-out
  picture stamped "exactly as instructed"). Beat 4 — the
  application queries the surface
  (vkGetPhysicalDeviceSurfaceFormatsKHR) and the (format,
  colorSpace) pair list returns, the VK_FORMAT_B8G8R8A8_UNORM rows
  repeating with different color spaces; the display-path chain
  (GPU, driver, compositor, cable, panel) below, the panel
  swapping to an HDR TV making the HDR10 pair row appear; the
  mastering-display metadata travelling as a separate envelope
  labelled VK_EXT_hdr_metadata, never merging with the tag.
  All clip text is white / light grey (no orange text); color is
  carried by diagram elements only.
- `timings.json` — ASR-anchored caption timings (make_timings.py,
  faster-whisper word onsets; cache /tmp/ep16-swapchain-asr-cache).
  One patch vs the Ep9 stock file: _expand_number handles "2084"
  (["twenty", "eighty", "four"] — ST 2084's spoken form), alongside
  the inherited "2020" case.
- `subtitles/` — 8 SRTs + EN Studio SRT from make_subtitles.py
  (cue counts: en 83, fr 75, es 72, it 74, pt-br 70, pt-pt 71,
  zh 63, pa 65), all sentence-aligned 1:1 with the English
  (12/12/9/11 sentences per beat). Translated scripts
  script.<lang>.md exist for fr/es/it/pt-br/pt-pt/zh/pa
  (machine-draft header; Spanish neutral tú, pt-BR and pt-PT
  genuinely different tracks). NO Hindi track (Ep9/Ep13 precedent;
  Hindi is the owner's separate call). Translated DUBS were not
  recorded (separate later step, series-wide).
- Intro/outro cards at hue 262.6° via build-tools/make_intro_
  cards.py / make_outro_cards.py. NOTE (Dec 4, 2026):
  make_intro_cards.py's fit_wrap() gained a per-line width check —
  Ep16's title is one 28-char word ("VK_EXT_swapchain_colorspace?")
  that wrap() never splits, so the line-count-only check rendered
  it at 60 px running off both card orientations; with the check
  the title fits on two lines in both orientations (verified by
  frame grabs). No other episode's card changes (their wrapped
  lines already fit at their chosen sizes). Portrait title ink
  spans ~x 58..662 (the tool's 620 px maxw centred) — the widest
  title in the series, noted for the record.
- TAIL_PAD = {1: 0.34, 2: 0.32, 3: 0.36} in panels.py,
  build_umbrella.py and make_clips.py — sized from the takes'
  measured fitted trailing tails (0.39 / 0.41 / 0.37 s, ASR
  speech_end vs fitted take length) for ~0.73 s of join air;
  segment tails are bridged by the room-tone bed at the takes' own
  pause floor (pause-centre probe, as Ep9) — never bare digital
  silence. The loudnorm PTS fix + graph-trim/mux-headroom encode
  treatment are inherited from Ep9's build_umbrella.py unchanged.

## Dec 4, 2026 — production + VM test-segment verification

Produced to BUILD-READY state per the owner's steering (Dec 4,
2026): NO VM finals — the deliverable finals come from the owner's
Mac rebuild (below). The encode chain was proven on the VM by
running build_umbrella.py only (segments + decode-assembled
plains; join_umbrella.py was NOT run, and the test outputs were
removed afterwards, leaving out/ empty):

- Segments (fitted take + TAIL_PAD): 75.73 / 80.76 / 71.88 /
  70.48 s; test plains 298.88 s landscape / 298.90 s portrait
  (analytic timeline 298.85 s), each h264 + AAC stereo 48 kHz.
- Per-segment loudness −16.03…−15.99 LUFS, TP −3.57…−1.65 dBTP;
  test plains −15.97 LUFS landscape / −15.99 LUFS portrait
  integrated (target −16 ± 0.5); landscape plain sample peak
  −3.41 dBFS (astats).
- Join verification (cross-correlation of each following beat's
  head against the landscape plain, Dec 3–4 method): joins 1→2 /
  2→3 / 3→4 correlate 0.9995 / 0.9997 / 0.9999 at sample-exact
  alignment (zero lag) — decode assembly is faithful, no drift.
- Subtitle embed proven on a /tmp copy of the test plain via
  join_umbrella.embed_subs: exactly 8 mov_text streams (eng
  default, spa, fra, ita, pan, por ×2, zho).
- Frame-verified: intro cards at hue 262.6° (title fits, both
  orientations), outro card, beat 1 travel/tag-fields/crossed
  gear/mirror inset, beat 2 menu + scRGB axis + blank
  pass-through tag, beat 3 ST2084/HLG tags + fields, pipeline +
  STAMPED LAST, failure case, beat 4 query + pair list + HDR TV
  row + metadata envelope; portrait test segments show the
  persistent beat banner (ink inside the safe margins), the clip
  in the centre band and burned captions in the MarginV 330 zone,
  factually identical to landscape.
- Chapters (from the fitted timeline): 0:10 A label, not a
  conversion / 1:25 The menu of meanings / 2:46 The HDR signals /
  3:58 The negotiation (chapters.md). Expected final length with
  intro card + outro + hold ≈ 315.9 s.
- NOT LAUNCHED — launch is the owner's call. The owner's Mac
  rebuild owns the deliverable finals:
  `python3 clean_all.py ep16-swapchain-colorspace` then the
  PATH-prefixed `build_all.py ep16-swapchain-colorspace`.
- Mac sync: script.md written to the Mac episode folder Dec 4,
  2026 via device files.write — 5,629 bytes, matching the VM file
  byte-for-byte (the device bridge flagged the write quarantined,
  its normal holding state); the remaining inputs (*.py,
  audio-umbrella, clips) flush via the dashboard cron.

## Intro-card title clipping — fixed Dec 4, 2026 (evening)

- Owner screenshot: the LANDSCAPE intro card in the Mac-built final
  read "What is / VK_EXT_swapch…" — the 29-char token ran off the
  right edge. Root cause was NOT the current tool: the Mac's
  intro-card.mp4 was the pre-fix render (477,541 B, written 17:14
  UTC), made by make_intro_cards.py before fit_wrap() gained its
  per-line width check. The fixed tool regenerated the card on the
  VM at 18:05 UTC (470,804 B), but cards are static inputs outside
  the dashboard cron's sync categories and that day's explicit card
  sync covered only Ep18–21 — so both Mac builds (first Ep16 build
  and the full 27-episode rebuild) kept consuming the stale card.
  The portrait card on the Mac was likewise the pre-fix render.
- Fix: cards regenerated with the current tool (fit_wrap resolves
  the title at 26 px landscape / 34 px portrait; the token line
  measures 462 px in the 488 px column). wrap() also gained a
  floor-size safety net: a word that cannot fit whole even at the
  minimum size is broken at its underscores (hard-split as a last
  resort), so wrap() never returns an over-wide line.
- Verified from the rebuilt VM finals (plains rebuilt, join
  re-run): landscape with-intro-outro 315.90 s, portrait 315.93 s,
  8 subtitle tracks each; intro-card frames from both finals show
  the complete title — landscape title ink x 746..1204 (75 px right
  margin), portrait x 59..658. Outro cards carry no episode title
  (series acrostic only) — nothing to clip; regenerated unchanged.
- All four cards + make_intro_cards.py synced to the Mac
  byte-verified; the owner's next build_all.py run for this slug
  (no clean needed — card-only change) picks the fixed cards up.

## Dec 6, 2026 — renumbered: Episode 16 → Episode 19 (the swapchain move)

Owner decision (Dec 6, 2026): this episode moves AFTER the PQ, HLOG
and Dolby Vision episodes — it becomes **Episode 19** (PQ is now 16,
HLOG 17, Dolby Vision 18). Folder slug unchanged. Intro + outro cards
regenerated at the new golden-angle hue 315.1° (was 262.6°). The VM
re-join (run before the owner's stop-VM-builds steering arrived)
verifies the new cards in the built finals: landscape with-intro-outro
315.90 s, portrait 315.93 s, 8 subtitle tracks each, all join checks
OK; intro/outro frames show the full title at the rose identity in
both orientations. The deliverable finals remain the owner's Mac build
(plain `build_all.py ep16-swapchain-colorspace`, no clean needed:
cards feed only the join). Reference audit FLAGGED this episode's
"last episode" framing (owner's call, NOT rewritten): beat 1 opens
"Last episode took H D R apart — P Q, H L G, the twenty twenty gamut"
and beats 2–3 cite "the full wide gamut from the last episode" and
"the two encodings from the last episode" — under the new order the
previous episode is Dolby Vision (18); the HDR episode those lines
describe is Episode 15, four back.

## Dec 6, 2026 — the three flagged cross-references FIXED (owner-approved)

The owner approved the proposed fixes ("Fix the five lines as
proposed", Dec 6, 2026), resolving the swapchain-move audit flags
above. Minimal edits, everything else in each sentence preserved:
beat 1 opens "The last episodes took H D R apart — P Q, H L G, Dolby
Vision — and left one question hanging."; beat 2's BT.2020 sentence
now reads "the full wide gamut from the H D R episodes"; beat 3 opens
"Two values exist purely to signal H D R — the two encodings you have
already met, wearing name tags." Applied in script.md, panels.py
NARR (DISPLAY derives), and make_subtitles.py's lists in all 7
languages. AUDIO: single-sentence splices per the Dec 1, 2026 Ep15
precedent — each changed sentence re-recorded alone with Rueful
Umbrella (avocado_v2:vd2_somber_umbrella), level-matched to the take
by speech RMS (gains 1.016 / 1.046 / 0.861), cut at the old sentence's
ASR word edges (faster-whisper word timestamps; pauses preserved
whole, 5 ms crossfades at the joins). Old takes preserved as
audio-umbrella/beat{1,2,3}-pre-swapchain-move.bak.mp3. Take deltas:
beat 1 +0.10 s, beat 2 +1.51 s (the new reading of the long BT.2020
sentence runs slower), beat 3 −0.01 s. ASR QC (faster-whisper small):
full-take transcriptions match the new script — the three changed
lines read exactly as approved, no repeats, no false starts, joins
clean. timings.json regenerated; VM test segments rebuilt (segments
75.85 / 82.44 / 71.98 / 70.51 s; the plain build_umbrella.py OOMs the
shared cell at beat 2's xfade loop, so the VM run used a
memory-trimmed loop variant producing content-identical segments —
production build_umbrella.py untouched). Subtitles regenerated via
make_subtitles.py (en 83 · fr 75 · es 72 · it 74 · pt-br 70 ·
pt-pt 71 · zh 64 · pa 65; zh +1 cue from chunking of the new beat-1
sentence). Segment-level ASR confirms all three lines in the built
segments. Owner rebuild: clean_all + build_all
ep16-swapchain-colorspace (clean mandatory — takes/captions changed).

## Dec 6, 2026 — launch package prepared (staging to follow)

Checklist instance created in publishing/publishing-checklist.md (mirrors
the Ep15 instance): title "What is VK_EXT_swapchain_colorspace?",
description with chapters and Previous → Ep18 (URL placeholder, filled
in at staging), tags = core + vulkan, swapchain,
vk_ext_swapchain_colorspace, hdr gaming, presentation, Facebook caption
in the settled format (Ep18 Reel URL placeholder pending the Feb 24,
2027 feed launch). chapters.md CORRECTED at this pass (2:46 → 2:48,
3:58 → 4:00 — the file still carried the pre-line-fix segment timings):
timestamps = 10 s intro card + cumulative analytic segment durations
75.84 / 82.40 / 71.88 / 70.48 (fitted take ÷ 0.92 + TAIL_PAD),
boundaries 1:25 / 2:48 / 4:00. All 8 Studio subtitle tracks prepared:
EN (swapchain.en.studio.srt, 83 cues, from make_subtitles.py) plus
fr 75 · es 72 · it 74 · pt-br 70 · pt-pt 71 · zh 64 · pa 65 generated
from the plain SRTs by the +10 s intro-card shift (verified to
reproduce the EN Studio file exactly). No Hindi track (owner's call,
still open). Thumbnail + reel cover verified against the NEW Episode 19
card (rose, hue 315.1°, full title fits): publishing/assets/
ep19-youtube-thumbnail.png + ep19-reel-cover-introcard.png. Mac finals
(317.60 / 317.70 s, clean build Dec 6, 2026, SUMMARY OK) are the
staging upload copies. Feed launch Wed Feb 24, 2027.

## Dec 6, 2026 — STAGED UNLISTED on YouTube

Staged from the Dec 6, 2026 launch package as https://youtu.be/fKDOE57IJ1s (Unlisted). Full package verified at staging: title "What is VK_EXT_swapchain_colorspace?", description with chapters verbatim (0:00 Intro / 0:10 A label, not a conversion / 1:25 The menu of meanings / 2:48 The HDR signals / 4:00 The negotiation, Previous → Ep18 https://youtu.be/nYvyz2gLxtU), 15 tags (core set + vulkan, swapchain, vk_ext_swapchain_colorspace, hdr gaming, presentation), custom thumbnail `publishing/assets/ep19-youtube-thumbnail.png`, category Science & Technology, audience Not made for kids, AI disclosure Yes, end screen → series playlist PLWO5bX6m1JgA. All 8 subtitle tracks published and verified in the watch-page CC menu with PLAIN "French" and PLAIN "Spanish" labels (Portuguese SPLIT into pt-BR + pt-PT; no Hindi track — owner's call, still open). NOT added to the playlist — it joins at the publish flip, with the Ep18 description/end-screen chain edits. Feed launch Wed Feb 24, 2027.

## Dec 6, 2026 — RENUMBERED to Episode 20 (HDR10/HDR10+ insertion)

Owner decision Dec 6, 2026: a NEW Episode 18, "What is HDR10 and
HDR10+?" (folder ep18-hdr10-hdr10plus), was inserted before Dolby
Vision. Swapchain: Ep19 → Ep20. Series is now 30 episodes.
Folder slug unchanged.

Cards: intro/outro regenerated at the new hue 92.7° (was 315.1°)
and verified from rendered frames ("What is
VK_EXT_swapchain_colorspace?", green, full title fits).
Publishing assets re-mapped by number: this episode's assets now
live at publishing/assets/ep20-youtube-thumbnail.png +
ep20-reel-cover-introcard.png (regenerated from the new cards);
the ep19-* assets now belong to Dolby Vision. Finals NOT rebuilt
on the VM — the owner's Mac re-join (plain build_all; the new
cards feed only the join) produces the corrected finals.

STAGING SUPERSEDED-PENDING: the Dec 6, 2026 Unlisted staging
https://youtu.be/fKDOE57IJ1s carries the old "Episode 19"
description and the old-hue (315.1°) card/thumbnail. It is NOT
deleted and must NOT be published as-is; it gets re-staged from
the rebuilt finals with the corrected Ep20 package in
publishing-checklist.md (its Previous line's Dolby Vision URL is
re-verified at the re-stage, since Dolby Vision is itself being
re-staged). Feed launch moved to Wed Mar 3, 2027.

Reference audit: beats 1–3 checked against the new order and
still correct ("the last episodes took H D R apart — P Q, H L G,
Dolby Vision"; "the full wide gamut from the H D R episodes";
"the two encodings you have already met"). Note only: the beat-1
recap list does not name HDR10/HDR10+ (now Ep18) — no false
claim; the owner's call whether that matters.

## Dec 6, 2026 — Folder renamed

Folder renamed ep16-swapchain-colorspace → ep20-swapchain-colorspace so the folder slug matches the episode number (Ep20), per the owner's Dec 6, 2026 decision. In-folder slug references (build/subtitle/timing scripts, subtitle filenames, out/ cut names) updated to match; earlier entries in this manifest keep the old slug as written.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 48 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending (unpublished episode — source fix + rebuild only).

## Dec 9, 2026 — menu panel fix (owner-approved via main chat)

The beat-2 menu annotated VK_COLOR_SPACE_BT2020_LINEAR_EXT as
"BT.2020 — linear only" and omitted the two HDR10 declarations.
Fixed in make_clips.py: the BT2020 gloss is now "BT.2020 — linear",
and two rows follow it immediately — VK_COLOR_SPACE_HDR10_ST2084_EXT
("Rec.2100 — PQ") and VK_COLOR_SPACE_HDR10_HLG_EXT ("Rec.2100 —
HLG") — sliding in with the BT.2020 sentence (group 8). The menu now
has 13 rows; row pitch tightened 34 → 30 px (y0 212, box 28) so the
last row clears the scRGB axis caption. Beat-2 clip re-rendered on
the VM (82.47 s, unchanged duration) and frame-verified at t=56 s
(new rows in, Adobe not yet) and t=80 s (full menu, no overlap with
the axis). Front-running check: PQ / HLG / HDR10 / Rec.2100 all
shipped in Ep16–18 — naming them is fine. FLAGGED, not changed:
beat-2 narration still says "B T twenty twenty is linear only …
a working space, not a delivery encoding" — the sentence is about
the BT2020_LINEAR enum specifically and beat 3 covers the HDR10
pair in full, but the phrasing sits in tension with the fixed
panel; owner's call whether to splice it. Full rebuild on the Mac
ran Dec 9, 2026 (SUMMARY OK; finals 317.60 / 317.70 s; the fix
confirmed in the final's own menu frame) and the episode was
RE-STAGED Unlisted the same day: https://youtu.be/K0FyxOSgSv0
(full package verified — title/description exact, 15 tags, custom
thumbnail, end screen → series playlist, 8 subtitle tracks with
plain French/Spanish labels, NOT in playlist). The Dec 8 staging
ueqVTpBPNSw was deleted Dec 9, 2026 after the replacement verified.

## Dec 9, 2026 (late) — Concept A intro + beat-3 stamp fix

- Beat 1 travel phase REWORKED to the owner's Concept A pick ("the
  delivery"): the frame starts as a grid of bare numbers at the
  application and resolves into the picture (sentence 2), the
  numbers flash back over it at "Pixels are just numbers", the
  untagged frame sets out at sentence 5 and the declaration tag
  FALLS AND STAMPS ON mid-journey (impact ring, settle bounce) at
  "the meaning has to travel with the image", gold pulses run the
  path, and at the display the three dials stop wobbling and LOCK
  one by one (overshoot + green flash) as the picture's grade
  settles. VM test segment (portrait + landscape) delivered to the
  owner Dec 9, 2026 late — verdict pending; NOT yet in the staged
  cut.
- Beat 3: the pipeline strip's tag box kept its "declaration"
  label while STAMPED LAST stamped over it (owner screenshot,
  Dec 9, 2026). Fixed at source: the label now clears 0.35 s
  before the stamp lands; the two texts never share the box.
  Beat-3 clip re-rendered on the VM and frame-verified.
- OPEN (owner flagged Dec 9, 2026): the beat-1 tag diagram's
  clean format/storage vs color-space/meaning split is wrong for
  _SRGB formats — VK_FORMAT_*_SRGB carries the sRGB transfer
  curve in the format itself (the Ep8 texture story). Fix scope
  proposed (slide line + dual-fed transfer field; optional
  narration splice) — owner's call pending.

## Dec 13, 2026 — Beat 1 "Numbers Fly" test segment (owner pick)

Owner, on the staged cut's beat-1 travel phase: "Can you generate a
more impressive animation sequence? This is boring." Three concepts
proposed; owner picked "numbers fly" and commissioned a test segment.
Implemented in make_clips.py beat1() phase 1, superseding the Concept A
travel treatment (the Dec 9 stamp + dial locks are kept; the with-A
file is backed up off-tree). The picture at the application dissolves
into 24 RGB triplet tokens (6x4 cells, each card printed with its own
cell's values), which unpack into a legible grid across the stage and
hover dim as an untagged cloud; the declaration stamps on beneath them
(T_HIT = A[4]+1.48); the tokens light, stream across in a staggered
current (0.28 s stagger, 2.0 s flights, alternating bows) with the tag
riding beneath, and re-form into the picture at the display cell by
cell as the dials lock (last arrival 36.52 s; grade restores off the
locks). Beat-1 clip re-rendered on the VM (75.93 s). Test segments in
~/workspace/ep20-beat1-testNF/ (landscape 75.85 s, portrait 75.87 s),
built with the production segment recipes; portrait delivered to the
owner Dec 13, 2026 — verdict pending. NOT in the staged cut
(K0FyxOSgSv0). On approval: one Mac rebuild of ep20 (this + the beat-3
stamp-overlap fix ride together), verify, re-stage.

## Dec 14, 2026 — Beat 1 cinematic plate rework (owner-approved direction)

Owner rejected the Numbers Fly test ("still pretty damn ugly... looks
like something that was done by someone who can't draw") and pointed
at Ep1's generated cinematic sequences as the bar; a generated proof
shot (grading suite, landscape dissolving into a digit-stream,
re-forming on a reference display) was approved Dec 14, 2026 ("Now
that's much better! You should do this more often" — saved as a
standing series direction: cinematic footage first, diagrams only for
genuinely diagrammatic subjects).

Implemented in make_clips.py beat1() phase 1 (the Numbers Fly file is
backed up off-tree at /tmp/ep20-make_clips-numbersfly.py): the flat
diagram/token rendering is gone. Two generated plates in clips/
(1280x720, 24 fps, 10.0 s each) carry the phase, read by a PlateReader
(ffmpeg rawvideo pipe, PIL + numpy + stdlib only; frames from 7.5 s
of the stream plate are cached in memory to serve the loop's
backward jumps):
- beat1-plate-opening.mp4 (render resolving on a workstation
  monitor), slowed to fill t < A[2] (source = t * 10/A[2]).
- beat1-plate-stream.mp4 from A[2]: source = t - A[2] until 7.5 s,
  then the final 2.5 s loops with 0.8 s crossfades (house loop_fc
  scheme, period 1.7 s).
Overlays on the plates: headline (640,560) fading in from A[2] and
subline (640,606) from A[4], over a soft black gradient band (alpha
<=120, y 515-675) for legibility; the declaration tag stamps at
26.4/lands 26.68 onto the desk beneath the reference display — tag
box (452,654)-(610,694), dials at cx 690/762/834, cy 671, labels at
cy+27 — timed to the grade snap, locks at 26.9/27.2/27.5. The
extension-name chip (pre-branch block unchanged) is re-drawn on top
of the plate inside the branch. Phases 2 and 3 are byte-identical
(sha256 of the phase 2/3 span verified before/after).

Beat-1 clip re-rendered on the VM: 2278 frames, 75.93 s, 7,643,845 B.
Test segments built with the production recipes (driver
/tmp/build_cine_test.py, reconstructed from build_umbrella.py after
/tmp/build_nf_test.py was lost): ~/workspace/ep20-beat1-testCINE/
ep20-beat1-CINE-landscape.mp4 (75.85 s) and
ep20-beat1-CINE-portrait.mp4 (75.87 s). Frame-verified at 5 / 20.5 /
24 / 27.2 / 36 s + portrait at 27 s: plates fill the frame, overlays
legible and clear of the picture, no diagram remnants. Two honest
notes: (1) the looped tail never shows the fully snapped frame
undiluted — the crossfade blends it back toward the flat head frames,
so the settled picture gently pulses on a 1.7 s period (soft, no hard
cut, but visible if you watch for it); (2) the extension chip at
(640,74) straddles the reference display's top edge in the tail —
legible, but it sits on the picture's sky rather than on dark wall.
Verdict pending. NOT in the staged cut (K0FyxOSgSv0), NOT synced to
the Mac. On approval: one Mac rebuild of ep20 (this + the beat-3
stamp-overlap fix), verify, re-stage.

## Dec 19, 2026 — owner review fixes: BT.2020 narration splice, beat-1 tail hold, beats 2–3 suite composite (VM build)

The owner reviewed the Dec 19, 2026 VM-built portrait final and
directed three fixes the same day; all three are in this build.
He is away from his Mac and authorized VM builds for now, so —
exceptionally — these finals were built on the VM
(clean_all.py + build_all.py ep20-swapchain-colorspace,
SUMMARY OK). NOT staged, NOT uploaded, nothing written to the
Mac; the staged Unlisted cut K0FyxOSgSv0 still carries the
pre-fix version and the re-stage rides the owner's word as
before. Pre-fix files are backed up in /tmp
(ep20-*-pre-fixes-2026-12-19.*) and the pre-splice take is
preserved in-folder as
audio-umbrella/beat2-pre-rec2100-fix.bak.mp3.

1. BEAT-2 NARRATION (accuracy). The owner: listing the color
   spaces is fine, "but you're making it sound like rec2020
   only had linear when its nonlinear equivalent is pq and
   hlg" — resolving the tension FLAGGED in the Dec 9, 2026
   menu-fix entry. Single-sentence splice per the Dec 6, 2026
   method (sentence re-recorded alone with Rueful Umbrella,
   avocado_v2:vd2_somber_umbrella; speech-RMS level match
   −0.82 dB; cut at the old sentence's ASR word edges — raw
   45.720–56.360 s — pauses preserved whole, 5 ms crossfades):
   OLD: "B T twenty twenty is linear only: the full wide gamut
   from the H D R episodes, no transfer curve — a working
   space, not a delivery encoding."
   NEW: "The B T twenty twenty entry is linear only: the full
   wide gamut from the H D R episodes, no transfer curve — a
   working space, not a delivery encoding; its nonlinear forms
   are separate entries on the menu — P Q and H L G, under
   Rec. twenty one hundred."
   The enum fact is kept (VK_COLOR_SPACE_BT2020_LINEAR_EXT is
   the linear entry) and the qualifier now sits in the same
   sentence, consistent with the beat-2 menu gloss ("BT.2020 —
   linear", "Rec.2100 — PQ", "Rec.2100 — HLG") and with beat
   3's HDR10 pair. Applied in script.md, panels.py NARR
   (DISPLAY derives: "The BT.2020 entry is linear only: …
   under Rec. 2100."), and the same sentence in all 7
   translated lists in make_subtitles.py (sentence counts
   unchanged, 12/12/9/11). Support changes: panels.py
   _display() gained "Rec. twenty one hundred" → "Rec. 2100";
   panels.split_sentences() rejoins a fragment ending in
   "Rec." (the abbreviation's period is not a sentence end);
   make_timings.py _expand_number() handles "2100" →
   ["twenty", "one", "hundred"] and strips a sentence-final
   period from numeric tokens ("2100."). ASR QC of the
   spliced take: full transcription matches the new script
   exactly, joins clean, no repeats. Take 75.51 → 83.44 s raw;
   timings.json regenerated (beat-2 speech end 81.61 → 90.28 s
   fitted; sentence 8 now spans fitted 49.46–70.37).
   Subtitle cue counts: en 85 · fr 77 · es 73 · it 75 ·
   pt-br 71 · pt-pt 73 · zh 65 · pa 66 (en/fr +2 cues from
   chunking the longer sentence). chapters.md boundaries
   moved: beat 3 at 2:56, beat 4 at 4:08 (was 2:48 / 4:00).

2. BEAT-1 TAIL HOLD (repetition). The owner confirmed the
   Dec 14 note's caveat: the stream plate's looped tail
   "gets repetitive". The 7.5–10.0 s loop with 0.8 s
   crossfades on a 1.7 s period is GONE: the plate now plays
   through once and holds its final, fully snapped HDR frame
   for the rest of phase 1 (PlateReader.frame clamps to the
   last frame; overlays unchanged — headline, subline, tag
   stamp at 26.4, dial locks, chip). Verified frame-by-frame
   over the hold region: the plate source is constant from
   the snap (~t 27.3) to the phase change at 38.63, and
   consecutive final frames in the hold are identical but
   for encoder noise; the only measured step sits exactly
   on an x264 keyframe boundary (clip frame 1000 = 4× the
   250 default keyint) — a one-time sub-perceptual
   re-encode step, not motion, and nothing like the old
   loop's 1.7 s pulse. Phases 2–3 and beats 2–4 content
   untouched by this fix.

3. BEATS 2–3 SUITE COMPOSITE (owner pick). The owner found
   beats 2 and 3 "kinda boring" as flat diagrams and chose
   to set them over the grading-suite plate environment
   from beat 1. make_clips.py gained suite_base(): beat 2
   composites over beat1-plate-opening.mp4, beat 3 over
   beat1-plate-stream.mp4 — each plate played once, slowed
   to span the whole beat, darkened to 55%, with a feathered
   dark backing (soft-edged, peak alpha 118, Gaussian 28)
   over the central panel area, following beat 1's
   gradient-band treatment. Panel content, wording,
   capitalization and timing cues are IDENTICAL to the flat
   versions — only the background changed. Frame-verified
   in both finals and both orientations: the full 13-row
   menu and glosses, the scRGB axis, the pipeline strip and
   the STAMPED LAST moment all read cleanly over the suite;
   the portrait centre band and burned captions (including
   the new beat-2 sentence) are legible throughout.

New finals (VM, with intro + outro): landscape 326.27 s,
portrait 326.33 s (were 317.60 / 317.70 — the +8.6 s is the
narration splice, exactly). Join self-checks OK (video/audio
326.27/326.26 and 326.33/326.31); exactly 8 embedded subtitle
tracks in each final (pt-BR + pt-PT split, no Hindi, as
before). Segments 75.85 / 91.03 / 71.98 / 70.51 s. Publishable
cuts collected into files/out/ as usual. The owner's remaining
Ep20 flags are untouched by this pass: the _SRGB slide fix
(Dec 9, 2026 entry) is still his call.

STAGED UPLOAD REPLACED (Dec 20, 2026): at the owner's request, the
staged Unlisted upload was replaced so he can verify the fixed cut.
NEW staged upload: https://youtu.be/jn9Xdd9bGQo (fixed cut, 326.23 s,
full package, 8 subtitle tracks). The previous staged upload
K0FyxOSgSv0 was DELETED the same day — never link it. Ep19's live
description was checked: it has no Next line, so no chain repair was
needed. (Records updated in the publishing checklist and Context.md.)

PUBLISHED (Dec 20, 2026): the owner approved the fixed cut on sight
of the re-upload and ordered it published. jn9Xdd9bGQo was flipped
Public Dec 20, 2026 and appended to the master playlist
PLWO5bX6m1JgA at position 20; Ep19's YouTube description gained its
Next line pointing here. Ep20 is YouTube LIVE. The Wed Mar 3, 2027
feed launch (Facebook Reel, profile share, LinkedIn last) stands as
scheduled in the release calendar.

## Dec 28, 2026 — HDR cinematic redo pass: _SRGB slide fix + beat-4 re-base + M1 gates

Owner-ordered HDR section redo (design doc:
files/doc-review/hdr-cinematic-redo-design-2026-12-28.md). ONLY
make_clips.py changed; narration, audio, subtitles, timings and
cards untouched. Per the owner's Dec 28, 2026 directives this is a
re-skin, not a re-design: every demonstration is carried over in
substance — beat 1's plate travel + tag stamp + dial locks, the
VkSurfaceFormatKHR two-halves tag diagram, the crossed conversion
gear and the mirrored input/output inset; beat 2's 13-row menu and
scRGB axis; beat 3's two-tags-one-frame, PROMISE stamp, pipeline
with STAMPED LAST and the failure case; beat 4's surface query,
pair list, display-path chain and separate metadata envelope.

1. _SRGB SLIDE FIX (the Dec 9, 2026 flag, commissioned now). In
   beat 1's enlarged-tag phase the Transfer function field is now
   DUAL-FED: when the field unfolds (A[8] + 1.1 s, i.e. once both
   tag halves have been named — format at A[7], color space at
   A[8]), a second feed line in the format half's cyan runs from
   the format half's centre bottom (440, 422) and joins the
   color-space half's existing feed at its midpoint (915, 436,
   marked with a junction dot), fading in with the field's own
   fade. At the same moment a slide line lands under the tag —
   centred at (640, 534), below the field boxes (bottom 508) and
   clear of the crossed gear that arrives at A[9] (top 556) —
   reading exactly: "_SRGB formats are the exception: the
   transfer curve rides in the format itself." (816 px wide at
   FR 21, fit_font cap 1100.) The tag's motion, the stamp timing
   (T_STAMP/T_HIT in phase 1) and all other cues are unchanged;
   narration does NOT change.
2. BEAT 4 RE-BASED. Beat 4 was still on the flat background; it
   now opens with suite_base("beat1-plate-opening.mp4", t,
   seg_dur(4)) — the beats 2–3 idiom (suite plate slowed to span
   the beat, darkened to 55%, feathered backing). Panel content,
   wording, capitalization and timing cues are byte-identical.
3. TEXT-PATTERN VERIFICATION (beats 1–3, Dec 27 patterns). Two
   M1 violations found and fixed with the canonical hdr_gate()
   helper (added to make_clips.py; HDR_CLEAR = 3.0): beat 2's
   headline "One swapchain image — many possible declarations"
   at (64, 64) and beat 3's headline "One finished frame" at
   (640, 84) were both live in the top zone from local t=0 under
   the header pill. M2: no successive same-baseline band lines
   exist in beats 1–3 (checked). M5: beat 1's y=606 subline,
   beat 3's field row (text at y 584) and failure-case stamp are
   each the single owner of the bottom zone in their scenes —
   no co-live second element; no change. Beat 1's top-zone items
   (extension chip at A[5], "The swapchain image" at phase 2)
   first appear mid-beat, after the pill window — no gate needed.
   Beat 4's beat-start was also checked on the re-based render:
   no text in the pill zone at local 0–2.9 s.
   GRADE NOTE (owner art direction, Dec 28, 2026): the suite
   plates are screens-in-a-dark-room material — deep blacks,
   glowing monitors, a specular sun flare on the reference
   display — and they carry the episode at full contrast around
   the panel margins; beats 2–4's suite_base treatment (55%
   plate + feathered backing under the panels only) is the
   section-consistent grade from Dec 19, kept so the diagrams
   stay legible without flattening the plate itself.

BUILD: Mac over SSH, make_clips.py pushed byte-verified (md5
dfb2c625edf306945d0625db3b1291a1 both sides), serialized through
the HDR build lock behind the Optics redo (waited 14:18–15:31
EST). First pass rendered all four clips and the umbrella, then
join_umbrella.py refused: a stale Dec 20 plain cut
(ep20-swapchain-colorspace-episode-landscape.mp4, old naming)
sat in out/ beside the new plain, tripping its exactly-one-plain
check. The two stale ep20-* plains were moved aside on the Mac
(~/ep20-stale-out-2026-12-28/, not deleted) and join_umbrella.py
alone was re-run under the lock — JOIN DONE, exit 0. No source
other than make_clips.py was touched at any point.

RESULT: landscape with-intro-outro 326.233 s (canonical 326.233
± 0.05), portrait 326.333 s, exactly 8 subtitle streams each.
Mac card files consumed unchanged by the chain (intro-card.mp4
md5 a03c65d0bd88751160ed7607576b3c47, outro-card-landscape.mp4
8f454d363c0b33c3dd8a08ed68adfe62 on the Mac — NOTE: the VM
folder's card copies hash differently, 9ba5daae… / 8379fee5…;
pre-existing VM↔Mac card mismatch, flagged for the coordinator;
the build never writes cards). Proof frames (every beat start at
local 0/0.3/1.5/2.6/2.75/2.9/3.2/3.8 s, the beat-1 tag phase at
local 51.0–60.0 s around the dual-feed moment, beat-4 settled
frames) in files/hidden_files/hdr-cinematic-backup-2026-12-28/
proof/swapchain-colorspace/ — read and verified: pill alone in
the top zone until 2.9 s on beats 2–3, headlines fully in at
3.8 s, dual feed + slide line clean with air above the crossed
gear, beat 4 fully legible over the suite plate. Staging package
refreshed at files/publishing/staging/hdr-section/
ep20-swapchain-colorspace/ (new master, thumbnail from the intro
card settled frame at 6.5 s, description.txt, subtitles/ copied
unchanged). NOT uploaded anywhere — staging only.
