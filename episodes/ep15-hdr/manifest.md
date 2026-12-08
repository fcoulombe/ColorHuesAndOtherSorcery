# Episode 13 — What is HDR? (High Dynamic Range) — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py` + `python3 make_portrait_clips.py` to rebuild
the clips, `python3 build.py` to rebuild every output into `out/`, and
`python3 make_subtitles.py` to rebuild the translated scripts + SRTs.

## Inputs
- `source.md` — verbatim manuscript from the author's Google Doc ("HDR"
  tab). Do not edit. The Doc's title spells it "Hight Dynamic Range" —
  the title card uses the corrected "What is HDR?" with subtitle line
  "High Dynamic Range".
- `script.md` — narration per beat, paraphrased from source.md (never
  read verbatim). ~434 words (display count), 6 beats. Spaced spellings
  for TTS ("H D R", "P Q", "H L G"); panels.py DISPLAY carries the
  caption text.
- `clips/beatN.mp4` — 1280x720, 10 s each, ALL programmatic
  (`make_clips.py`, PIL/numpy, 15 fps → 30 fps): no generated video was
  needed (0 of the 8-clip allowance used), no people, all text rendered
  programmatically.
  - beat1: brightness-range bar stretching SDR (100 nits) → HDR
    (10,000 nits) on a log scale; three pillars appear in turn
    (TRANSFER PQ/HLG · GAMUT to Rec.2020 · BIT DEPTH 10/12-bit) under a
    "standardized as Rec.2100" bracket.
  - beat2: coverage bars animating to 35.9% (Rec.709) / 53.6% (DCI-P3) /
    75.8% (Rec.2020) of the CIE 1931 diagram (CIE 1931 = 100%), with live
    % counters; 16-bit recommendation; ACES chip. (Figures corrected
    Nov 26, 2026 — see "Beat-2 coverage fix" under Known issues.)
  - beat3: PQ curve traced over a gamma/power curve on a log axis
    (0 → 10,000 nits), travelling marker with live nits readout; banding
    comparison strips (stepped power curve "needs 15 bits" vs smooth
    "PQ at 12 bits: no visible banding").
  - beat4: HLG curve drawn in two segments — gamma in the shadows, log
    in the highlights — the halves highlighted in turn; "backward
    compatible" badge; HLG format note (BT.2020 · 10-bit).
  - beat5: metadata timeline — six-scene film strip; one static HDR10
    card spanning the film (ST 2086 · MaxCLL · MaxFALL) vs per-scene
    dynamic cards (HDR10+/Dolby Vision) lighting up under a sweeping
    playhead with per-scene nits values.
  - beat6: Dolby Vision — "2014, the FIRST HDR format"; dual-layer
    stack (base layer, then enhancement layer building on top);
    dynamic-metadata notes; mastering coverage bar animating to 99%
    of DCI-P3.
  - Beat → clip assignment: 1→beat1 … 6→beat6 (identity).
  - `clips/portrait/beatN.mp4` — the same six animations re-laid-out
    natively for 720x1280 (`make_portrait_clips.py`).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Regenerable from
  script.md; archived because voice renders vary slightly.
- Series assets (shared, in `../../episode/`): sting/outro MP4s (48k
  versions), cover `../../cover-page-image.png`.

## Build (build.py — copied from Episode 6, retitled)
1. Per beat: loop the clip to the narration length, narration slowed
   (atempo 0.92), stereo 48 kHz, topic-header overlay (~2.9 s, inside the
   beat) → `out/seg/segN.mp4` (1280x720). Headers: "High Dynamic
   Range", "Wide Color Gamut", "PQ", "HLG", "HDR10 / HDR10+",
   "Dolby Vision".
2. Concat → `out/ep16-hdr-episode-landscape.mp4`; sting + 2.5 s title
   card prepended → `-with-intro.mp4`; + outro → `-with-intro-outro.mp4`.
3. Portrait (NEW pattern): NO persistent panel. Each beat's
   portrait-native visual fills the full 720x1280 frame, header overlays
   the first ~2.9 s, burned-in captions (.ass, word share, panels.py) →
   `out/ep16-hdr-episode-portrait-native.mp4` + `-with-intro` /
   `-with-intro-outro` versions.
4. Title card: EP_LABEL "EPISODE 16", EP_TITLE "What is HDR?", subtitle
   line "High Dynamic Range", over the blurred darkened cover.
5. BUILD NOTE (Nov 26, 2026): the VM rebooted twice and the runtime
   killed long foreground processes while ~10 episodes built in
   parallel, so build.py completed the landscape episode and portrait
   segments 1–4, and the remaining steps (portrait segments 5–6,
   portrait concat, title cards, joins) were finished by
   `finish_build.py`, which replicates build.py's ffmpeg calls exactly.
   On a quiet machine, plain `python3 build.py` reproduces everything.

## Subtitles (make_subtitles.py)
- `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`,
  `script.zh.md`, `script.pa.md` — machine drafts, sentence-aligned 1:1
  with the English (37 sentences), glossary renderings for core terms
  (color space, bit depth, banding, display/screen). Each headed
  "Machine draft — native review recommended before publishing."
- `subtitles/ep16-hdr.<lang>.srt` for en/fr/es/it/pt/zh/pa — one cue per
  sentence, word-share timing within each beat, timed to the plain
  episode: 37 cues in every language; last cue ends at 196.567 s
  (regenerated Nov 26, 2026 after the beat-2 fix).
- Punjabi has no TTS by design; its subtitle track is the primary
  localization.

## Verification (Nov 26, 2026; re-verified after the beat-2 fix)
- Plain landscape runtime 196.59 s (3:17); portrait 196.59 s;
  with-intro 205.12 / 205.12 s; with-intro-outro 211.12 / 211.12 s.
  Segment durations: 26.40 / 39.47 / 36.07 / 32.03 / 29.63 / 32.97 s.
  (Pre-fix runtimes were 195.95 / 204.49 / 210.49 s; beat 2's segment
  grew 38.83 → 39.47 s with the re-recorded narration.)
- Every `out/` file: video duration == audio duration within 0.03 s;
  audio stereo (2 ch) 48 kHz; 1280x720 / 720x1280.
- Volumedetect, 26 s windows, landscape with-intro-outro: no silent
  windows — sting/title window mean −20.9 dB, narration windows −31.2
  to −31.9 dB, final window (narration tail + outro) −23.4 dB (title
  card itself is silent by design, inside the first window).
- Frame grabs viewed (verify/final/): topic headers at beat starts in
  both orientations ("High Dynamic Range", "Wide Color Gamut");
  landscape PQ beat grabbed twice ~5 s apart shows the diagram
  animating (curve mid-trace → completed curve + "PQ — ST 2084" label
  + banding strips); portrait beat 5 shows the static-vs-dynamic
  metadata cards filling the full frame with burned-in captions and NO
  persistent panel; stills/beat2.png shows the finished coverage bars
  at exactly 35.9 / 53.6 / 75.8%.
- Beat-2 fix frame grabs (verify/fix/, from the ASSEMBLED plain
  episodes at 35.4 s): landscape title reads "SHARE OF ALL VISIBLE
  COLORS (CIE 1931 = 100%)" with bars at 35.9 / 53.6 / 75.8%; portrait
  reads "CIE 1931 = 100%" with the same bars, and its burned-in
  caption shows "…can see, the CIE 1931 diagram, and the gaps are
  stark. Rec.2020…" — the corrected wording is in the video itself.

## Known issues / source quality
- SOURCE QUALITY: the source's ACES section is TRUNCATED — it ends at
  "These color spaces all have a few common characteristics:" with
  nothing after. The narration therefore keeps ACES to one brief
  mention (the Academy's system, built for wide-gamut work) and the
  beat-2 visual carries only an ACES name chip; no characteristics are
  claimed. The rest of the source (WCG coverage figures, PQ, HLG,
  HDR10/HDR10+, Dolby Vision, static/dynamic metadata) is solid.
- BEAT-2 COVERAGE FIX — APPLIED Nov 26, 2026 (user-approved; this
  supersedes the adjudication note that stood here). The episode
  originally followed the task brief's coverage mapping (Rec.2020
  77.6% / DCI-P3 53.6% / Rec.709 35.9% "of CIELAB"). Adjudication
  against Wikipedia showed the brief was WRONG and the manuscript
  right: per the Rec. 2020 article, 35.9% (Rec.709), 53.6% (DCI-P3)
  and 75.8% (Rec.2020) are coverage of the CIE 1931 color space — not
  CIELAB; per the Wide-gamut RGB article (quoted verbatim in
  source.md), 77.6% of CIELAB is the Adobe Wide Gamut RGB space. The
  beat mixed two metrics and misattributed 77.6% to Rec.2020. Fix as
  applied, beat 2 only: narration "the C I E L A B space" → "the C I E
  nineteen thirty-one diagram" and "seventy-seven point six" →
  "seventy-five point eight" (script.md + panels.py); coverage bars
  re-animated to 35.9 / 53.6 / 75.8 with the "CIELAB = 100%" labels
  changed to CIE 1931 (make_clips.py + make_portrait_clips.py, beat-2
  clips regenerated); beat-2 narration re-recorded (Helio,
  avocado_v2:MAI_03; raw 36.288 s vs 35.712 s before); all 6 outputs
  rebuilt via build.py; all 7 SRTs + the 6 translated scripts
  regenerated with the corrected figure/wording in every language
  (make_subtitles.py). Nothing else in the episode changed.
- Beat 3's PQ curve is a simplified monotonic shape illustrating the
  code-value → log-luminance relationship, not a sample-accurate plot
  of ST 2084; the endpoint (10,000 nits) and the 12-bit vs 15-bit
  banding claims are as sourced.
- Portrait/landscape topic header (first ~2.9 s) briefly overlaps the
  diagrams' own top title text on beats whose diagram title sits at the
  top of the frame (most visible on beat 1, "BRIGHTNESS RANGE" behind
  the "High Dynamic Range" header). The header stays fully legible;
  cosmetic only — same known pattern as Episode 6.
- Build interruptions (VM reboots + parallel-build CPU contention)
  required the finish_build.py completion described above; all outputs
  were verified after assembly, so no deliverable is affected.

## No-progressive-reveal fix + ACES pronunciation (Nov 26, 2026)
- User flagged beat 1's Rec.2100 summary page: information was doled
  out progressively (HDR bar extension growing, three pillar cards
  appearing one by one, bracket + "Standardized as Rec.2100" only at
  8.4 s), making the page hard to read. Audit of make_clips.py +
  make_portrait_clips.py found the same pattern in ALL SIX beats:
  withheld text blocks, labels, badges and closing lines in every
  beat, counting counters in beats 2 and 6, beat 3's banding strips
  and PQ label withheld until mid-clip, beat 6's enhancement layer
  and metadata text revealed late.
- Fix (visual only): both clip scripts rewritten — every page is
  COMPLETE from frame 1; the only emphasis motion is a highlight ring
  following the narration sentence by sentence (word-share timing,
  the same basis as the burned-in captions), plus the two genuine
  demonstrations: beat 3's PQ marker sweeping code value → nits while
  the narration explains the mapping (then parked at 10,000 nits),
  and beat 5's playhead sweeping the per-scene dynamic cards. Beat 4
  keeps its phase highlighting of the HLG curve halves (the dimmed
  half stays visible; labels, badge and format note are now present
  from frame 1). Beat 2's highlight follows the narration's own order
  (Rec.2020 → DCI-P3 → Rec.709 → 16-bit note → ACES chip), not the
  rows' top-to-bottom order. Clips re-rendered at 30 fps native,
  FULL segment length (the build no longer loops them), sentence
  case throughout (standard 11). Two pre-existing layout collisions
  fixed along the way: beat 5's film-strip title overlapped the
  sprocket holes; beat 3's strips highlight ring clipped its label.
- ACES pronunciation: beat 2's spoken "A C E S" → "Aces" (script.md
  + panels.py NARR; the DISPLAY chain now maps "Aces" → "ACES" so
  captions still render ACES). Beat 2 re-recorded with Rueful
  Umbrella (avocado_v2:vd2_somber_umbrella): new take 40.368 s vs
  the old take's 37.800 s (pace variance, not a dragged take;
  old take preserved as `beat2-letteraces.bak.mp3` at this folder's
  root). ASR-verified word-exact against the script, "ACES" as one
  word, no false start, no silences > 1.2 s.
- Durations: segment 2 grew 41.10 → 43.88 s; segments 1, 3, 4, 5, 6
  unchanged (31.57 / 39.53 / 32.87 / 36.27 / 35.80 s). New plain
  runtime 219.94 s in both orientations (Umbrella segment sum was
  217.13 s). Subtitles regenerated: 37 cues × 7 languages; joins
  rebuilt with the 7 tracks embedded. Audio stereo 48 kHz
  throughout; video duration == audio duration in the joined files.
- Recorded in Context.md as visual standard 12 ("No progressive
  reveal"); the pronunciation rule there now also lists ACES =
  "Aces" and the SMPTE exception (stays "S M P T E" by owner
  ruling — do not fix).
- Verification frames: `verify/fix2/` (clip-level start/mid/end,
  all beats, both orientations) and `verify/fix2/final/` (same,
  grabbed from the built plains).

## Mac sync
- DONE Nov 26, 2026: the whole folder (minus title_frames_*,
  out/seg, out/pseg, __pycache__, build-log.txt and the out/*.txt
  concat lists — all regenerable intermediates) was copied to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep16-hdr/ on
  Francois's MacBook Pro; every files.write returned ok with matching
  byte counts. No file exceeds 50 MB.
- Beat-2 fix re-sync, Nov 26, 2026: every file changed by the fix
  (script.md + 6 translated scripts, panels.py, make_clips.py,
  make_portrait_clips.py, make_subtitles.py, this manifest,
  audio/beat2.mp3, clips/beat2.mp4 + clips/portrait/beat2.mp4,
  panels/beat2.ass, stills/beat2.png, all 7 SRTs, both title cards,
  all 6 outputs in out/, and the verify/fix/ frame grabs) was copied
  over the Mac copies; every files.write returned ok with matching
  byte counts. The Mac was offline on the first attempt and the
  standing one-retry rule succeeded.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 25 on-screen strings (make_clips.py + make_portrait_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.
- No-progressive-reveal + ACES re-sync, Nov 26, 2026: every file
  changed by this fix (make_clips.py, make_portrait_clips.py,
  panels.py, script.md + 6 translated scripts, this manifest,
  audio-umbrella/beat2.mp3, beat2-letteraces.bak.mp3, all 12 clips,
  all 6 stills, all 7 SRTs, all 6 caption panels, all 6 outputs in
  out/, the verify/fix2/ frame grabs, and the project Context.md)
  was copied over the Mac copies; every files.write returned ok
  with matching byte counts (129 files).

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-524, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 262.6° (accent lands at ~288.6° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (262.6°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py + make_portrait_clips.py) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. The timing windows were KEPT — frame3's PQ marker and frame5's metadata playhead read them; only the ring selection/drawing and the dead box tables were removed. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 60 frames compared (6 beats x 2 orientations), max 2.59% (land beat 5, the metadata page whose ring walked the table rows). Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

## Nov 28, 2026 — series reorder: this episode is now Episode 10 (was 16)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 157.6°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 10" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Nov 28, 2026 — beat-1 cross-reference fixed (Episode Eight → Episode Twelve)
The reorder broke beat 1's closing sentence: "That whole package is what Rec. twenty-one hundred, from Episode Eight, standardizes." — BT Standards is now Episode 12 and comes AFTER this episode (Ep10), so the backward reference was both wrong-numbered and wrong-directioned. Owner directed the fix. New sentence (smallest natural rewrite, forward-pointing): "That whole package is what Rec. twenty-one hundred standardizes, and Episode Twelve takes that standard apart." Applied everywhere the beat-1 text lives: script.md, panels.py NARR[0] (captions derive from it), make_subtitles.py's embedded translation lists, and the regenerated script.<lang>.md + subtitles for fr/es/it/pt/zh/pa (each translation's closing sentence rewritten the same way — forward reference to episode twelve). Beat 1 re-recorded with Rueful Umbrella (avocado_v2:vd2_somber_umbrella): new take 32.568 s vs old 29.040 s (text grew 75 → 79 words; pace ~146 vs ~155 wpm — normal variance, not a dragged take). Old take preserved as audio-umbrella/beat1.mp3.bak. ASR QC (faster-whisper small.en): full-take transcription matches the new script, isolated-window check on the closing sentence confirms "episode 12 takes that standard apart" is what is spoken; no false starts, no repeats, no silences > 1.2 s. Segment 1 grows 31.57 → 35.40 s (take ÷ 0.92, no TAIL_PAD in this episode); beats 2–6 unchanged (43.88 / 39.53 / 32.87 / 36.27 / 35.80 s). Subtitles regenerated via make_subtitles.py against the new segment-1 duration (EN 65 cues; the closing cue "and Episode Twelve takes that standard apart." ends beat 1 at 00:00:35,400); panels/beat1.ass regenerated via panels.write_ass at 35.40 s. Verified: zero occurrences of the old wording ("Episode Eight" and its six translations) in any live script, subtitle, caption or code file. Sweep of the rest of the narration: beats 2–6 contain NO episode-number references — beat 1's was the only one. (The "Episode 16" in file headers is the retained slug/production numbering, not narration; the Google Doc's HDR tab was checked read-only and does NOT carry the claim — its only "Episode" mention is its own current tag, "Episode 10: What is HDR?".) Owner rebuild: clean_all + build_all ep16-hdr (segment cache — clean mandatory).


## Dec 1, 2026 — series renumber (Ep7 split): this episode is now Episode 11 (was 10); beat-1 cross-reference fixed (Episode Twelve → Episode Thirteen)

The Ep7 split (see ep13-sdr/manifest.md) shifted the old Episodes 8–17 to 9–18: this episode is now Episode 11, and BT Standards — the episode that "takes that standard apart" — is now Episode 13 (was 12). Card hue follows the new number: 295.1° (build-tools/make_intro_cards.py); intro/outro cards regenerated. Beat 1's closing sentence updated in script.md, panels.py NARR[0], make_subtitles.py's embedded translation lists, and script.<lang>.md for fr/es/it/pt/zh/pa (épisode treize / episodio trece / episodio tredici / episódio treze / 第十三集 / ਐਪੀਸੋਡ ਤੇਰਾਂ).

AUDIO — completed Dec 1, 2026 (verification pass): the re-record/splice did NOT land in the first pass (ASR of the shipped take still heard "episode 12"), so it was done in the verification pass: the closing sentence alone was re-recorded with Rueful Umbrella (avocado_v2:vd2_somber_umbrella) and spliced into the existing take — cut in the inter-sentence pause after "bands." (24.77 s), the new sentence level-matched to the take (gain 0.617) with the pause length preserved (~0.97 s vs 0.94 s) on the take's own floor. New take 33.380 s (was 32.568 s); segment 1 becomes 33.380 / 0.92 = 36.283 s (no TAIL_PAD in this episode). Old take preserved as audio-umbrella/beat1-pre-renumber.bak.mp3 (the Nov 28 take remains beat1.mp3.bak). ASR QC (faster-whisper small): full-take transcription matches the script and the closing sentence reads "episode 13 takes that standard apart"; no repeats, no false starts. Subtitles regenerated via make_subtitles.py (EN closing cue now "and Episode Thirteen takes that standard apart."). Owner rebuild: clean_all + build_all ep16-hdr (clean mandatory — take changed).

**VM chain verification — Dec 1, 2026.** build_umbrella.py + make_subtitles.py + join_umbrella.py run on the VM with the spliced take: plains 224.652 s (both orientations; +0.88 s vs the pre-splice 223.77 s, exactly the segment-1 growth 35.400 → 36.283 s); finals with intro/outro 241.67 s, 7 subtitle streams. Regenerated EN SRT (65 cues): the closing cue "and Episode Thirteen takes that standard apart." ends at 00:00:36,283 — beat 1's new length to the millisecond. Zero occurrences of the old "Episode Twelve" wording remain in any live script, subtitle, caption or code file (the surviving "Twelve bits of PQ" is bit depth, beat 2 — correct).

**LUT insertion renumber — Dec 3, 2026.** The new Episode 9 ("What is a LUT?") shifted this episode from 13 to 14 (folder ep13-hdr → ep14-hdr) and BT Standards from 9 to Episode 10, so beat 1's closing line changed again: "Episode Nine" → "Episode Ten". Updated in script.md, panels.py NARR, make_subtitles.py's embedded translation lists, script.<lang>.md (fr/es/it/pt/zh/pa) and all 7 SRTs. Unlike the Dec 1 splice, beat 1 was RE-RECORDED whole with Rueful Umbrella (avocado_v2:vd2_somber_umbrella): new take 30.40 s; the previous take is preserved as audio-umbrella/beat1-pre-lut-insert.bak.mp3. Card hue follows the new number: 347.6°; intro/outro cards regenerated. Owner rebuild: clean_all + build_all ep14-hdr (clean mandatory — take changed).


## Dec 6, 2026 — standard-name chips audit + launch package prepared

**STANDARD-NAME CHIPS AUDIT — Dec 6, 2026:** under the owner's Dec 5, 2026 standing rule (standard names on screen when mentioned), every designation in Ep15's narration was audited against the episode's timing basis — this episode has NO timings.json/ASR; timings are word-share (panels.py NARR windows, the same basis as the burned captions; final-cut = beat-local + 10 s intro + prior segments). Covered as designed: beat 1's PQ and HLG (the "Transfer — PQ / HLG" pillar card, present from frame 1), Rec.2020 (the "Color gamut — Up to Rec.2020" pillar card) and Rec.2100 (the "Standardized as Rec.2100" bracket line); beat 2's CIE 1931 (page title "Share of all visible colors (CIE 1931 = 100%)"), Rec.2020 / DCI-P3 / Rec.709 (the coverage-bar labels; Rec.709's label carries "(SDR)" for the SDR mention in the same sentence) and ACES (the ACES box, plus the timed "ACES" sub-section title at the mention sentence); beat 3's PQ (the timed "PQ" title and the "PQ — ST 2084" curve label) and ST 2084 (same curve label; portrait sub-line "0 → 10,000 nits · ST 2084"); beat 4's HLG (page title "HLG — Hybrid Log-Gamma (BBC + NHK)"), BBC and NHK (same title) and BT.2020 (the "HLG format: BT.2020 primaries · 10-bit" note; SDR is carried by "The SDR shape — old displays still read it"); beat 5's HDR10 (the static-metadata card heading and the beat header), ST 2086, MaxCLL and MaxFALL (the card's "ST 2086 mastering display · MaxCLL · MaxFALL" line) and HDR10+ (the "HDR10+ / Dolby Vision — dynamic, per scene:" heading, plus the timed "HDR10+" title at the mention); beat 6's Dolby Vision (the beat header — the beat's subject) and DCI-P3 (the mastering coverage bar and its "At least 99% of DCI-P3" line). **Three gaps found, all in beat 3's closing sentence** — "PQ is the engine inside HDR10, HDR10+, and Dolby Vision": none of the three designations appears anywhere in beat 3's visuals in either orientation (they existed only in the captions). Fix: a `name_chip()` in the Ep10/Ep14 design (dark (26,26,34) rounded chip, bold white 30 px designation, muted 18 px caption, 3 px outline, fade + 10 px rise over 0.35 s) added to `frame3()` in both make_clips.py and make_portrait_clips.py — the three chips fire in sequence at their word-share onsets within sentence 6 (segment-local 34.47 / 36.16 / 38.68 s; final-cut ≈2:01.4 / 2:03.1 / 2:05.6), each replacing the previous, the last held to the segment end: "HDR10" / "PQ · static metadata" (orange outline), "HDR10+" / "PQ · dynamic metadata" (cyan), "Dolby Vision" / "PQ · dynamic, dual layer" (green). Placement: landscape in the PQ plot's empty mid-left grid (200, 176), clear of both curves at every rise phase; portrait right of the parked nits readout (340, 700), below the plot, clear of the strips, the caption zone and the persistent "PQ" title (the Ep14 portrait lesson). Beat-3 clips re-rendered (30 fps, both orientations, ONLY_BEATS=3); VM clean rebuild SUMMARY OK Dec 6, 2026: finals UNCHANGED (238.43 s both orientations, 7 subtitle streams; cue counts en 65 · fr 58 · es 58 · it 57 · pt 55 · zh 48 · pa 53 — chips are visual only); frames verified at all three chip moments in both finals (verify-chips/). NOT touched, per standing flags: the salmon-red "Power curve: visible steps — needs 15 bits" line (owner's call) and all narration. Front-running note (reported, not rewritten): beats 3 / 4 / 6 give PQ, HLG and Dolby Vision a full survey beat each — that is this episode's designed role as the HDR overview (the family is its subject); Ep17 / Ep18 / Ep19 own the depth.

**LAUNCH PACKAGE — Dec 6, 2026:** the Ep15 instance was created in publishing/publishing-checklist.md (title "What is HDR?", description with the chapters below and Previous → Ep14 https://youtu.be/z4ZkvIZ2sOY, tags = core set + hdr, high dynamic range, rec.2100, pq, hdr10, Facebook caption in the settled format with the Ep14 Reel line pending the Jan 27 feed launch). chapters.md created in this folder (0:00 Intro / 0:10 High Dynamic Range / 0:43 Wide Color Gamut / 1:26 Transfer: PQ/HLG / 2:06 HLG / 2:39 HDR10 / HDR10+ / 3:15 Dolby Vision — 10 s intro + cumulative segments 33.04 / 43.88 / 39.53 / 32.87 / 36.27 / 35.80). All 7 Studio SRTs prepared (plain + 10 s intro shift; en 65 · fr 58 · es 58 · it 57 · pa 53 · pt 55 · zh 48 cues; every first cue at 10.000 s and each track's first cue is the episode's own "What is HDR?" opening in its language; Portuguese is a SINGLE unsplit track; NO Hindi track — owner's call, still open). Assets generated: publishing/assets/ep15-youtube-thumbnail.png and publishing/assets/ep15-reel-cover-introcard.png (settled 6.5 s frames of the landscape / portrait intro cards — the Ep14 method, pixel-verified against Ep14's asset). Card hue 125.1°. NO studio dubs recorded. Feed launch Wed Jan 27, 2027. Staging (Unlisted) follows from this package.


## Dec 6, 2026 — STAGED UNLISTED on YouTube

Staged from the Dec 6, 2026 launch package as https://youtu.be/XPagwMi7E6A (Unlisted). Full package verified at staging: title "What is HDR?", description with chapters verbatim (0:00 Intro / 0:10 High Dynamic Range / 0:43 Wide Color Gamut / 1:26 Transfer: PQ/HLG / 2:06 HLG / 2:39 HDR10 / HDR10+ / 3:15 Dolby Vision, Previous → Ep14 https://youtu.be/z4ZkvIZ2sOY), 15 tags (core set + hdr, high dynamic range, rec.2100, pq, hdr10), custom thumbnail `publishing/assets/ep15-youtube-thumbnail.png`, category Science & Technology, audience Not made for kids, AI disclosure Yes, end screen → series playlist PLWO5bX6m1JgA. All 7 subtitle tracks published and verified in the watch-page CC menu with PLAIN "French" and PLAIN "Spanish" labels (Portuguese a single track; no Hindi track — owner's call, still open). NOT added to the playlist — it joins at the publish flip, with the Ep14 description/end-screen chain edits. Feed launch Wed Jan 27, 2027.

## Dec 7, 2026 — HDR fact-check fixes (owner-approved) + capitalization sweep

Source: files/doc-review/hdr-block-fact-check-2026-12-07.md
(80 claims audited: 72 correct, 7 imprecise, 1 wrong); owner
decision Dec 7, 2026: "Fix the wrong line and all 7 imprecise
ones." This episode carries 2 of the 8 fixes, both applied by
single-sentence splice (Rueful Umbrella re-record of the changed
sentence only, speech-RMS level match, cut at the old sentence's
ASR word edges, pauses preserved whole, 5 ms crossfades; pre-fix
takes kept as audio-umbrella/beatN-pre-fact-check.bak.mp3):

1. Beat 2 (IMPRECISE) — OLD: "A wider gamut stretches the same
   bits further apart, so sixteen bits are recommended for
   wide-gamut work, to keep gradients smooth." NEW: "A wider
   gamut stretches the same bits further apart — which is why
   H D R delivery uses ten or twelve bits, and why production
   formats like Aces store the picture as sixteen-bit
   half-floats, to keep gradients smooth." Gain 0.476; take
   40.37 → 46.04 s. ASR similarity 0.967, spot-check exact;
   built seg2 verified.
2. Beat 4 (IMPRECISE) — OLD: "Because the shadow half matches
   S D R, H L G is backward compatible: an S D R display can
   still show a watchable picture." NEW: "Because the shadow
   half follows the familiar gamma curve, H L G is backward
   compatible: an S D R display that can handle the Rec. twenty
   twenty container can still show a watchable picture."
   Gain 0.523; take 30.24 → 35.37 s. ASR similarity 1.000;
   built seg4 verified.

script.md, panels.py (NARR) and make_subtitles.py updated with
every other sentence byte-identical; translations of both
sentences written into all languages. Subtitles regenerated
(en 67 · fr 61 · es 61 · it 60 · pt 58 · zh 49 · pa 55
cues) and the 7 Studio SRTs re-derived as embedded + 10.0 s.
Segments (VM test build): 33.04 / 50.04 / 39.53 / 38.45 /
36.27 / 35.80 s; chapters moved to 1:33 / 2:12 / 2:51 / 3:27;
corrected finals ≈ 250.2 s. The staged upload
https://youtu.be/XPagwMi7E6A carries the OLD lines and is
replaced after the owner's clean rebuild.

CAPITALIZATION (owner, Dec 7, 2026; Context.md standard 17):
sentence-style diagram fragments capitalized ("Built for
exactly this", "Work in 16-bit for smooth gradients", "Not one
average guess", "Per shot, per frame —", "Tuned to your
display", "Per frame — tuned to your display"); titles were
already Title Case. Affected clips re-rendered (beats 2, 4, 6
landscape; 2, 4, 5, 6 portrait).
