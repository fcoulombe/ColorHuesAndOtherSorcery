# Episode 6 — What is Dynamic Range? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here to rebuild every output into `out/`;
`python3 make_clips.py` / `make_portrait_clips.py` rebuild the
programmatic clips (all beats since the Nov 26 QA rework; pass beat
numbers to rebuild only those);
`python3 make_subtitles.py` rebuilds the translated scripts + SRTs.

## Inputs
- `source.md` — verbatim manuscript section from the author's Google Doc
  ("Color Fundamental" tab): Dynamic range, Gamma / ITU-R BT.1886, Tone
  mapping. Do not edit.
- `script.md` — narration per beat, paraphrased from source.md (never read
  verbatim). ~460 words, 6 beats. Spaced spellings for TTS ("S D R",
  "B T eighteen eighty-six"); panels.py DISPLAY carries the caption text.
- `clips/beatN.mp4` — 1280x720, text-free, no people. Beats 3–6 are
  10 s loops; beats 1–2 are full-segment programmatic animations
  (29 s / 28 s) since the Nov 26 QA rework (see QA fixes section).
  - beat1 (generated, media.generate_video — REPLACED Nov 26 by the
    programmatic stops counter, kept here for provenance): "A dramatic sunset landscape
    over a lake and dark forest silhouette, brilliant glowing sky with
    detailed clouds near the sun and deep black shadows in the foreground
    trees, extreme contrast between the brightest sky and darkest shadow,
    slow subtle camera drift, cinematic, no people, no text" — archived
    raw render kept alongside (media-generation-*.mp4).
  - beat2 (generated, v2): "Close-up of a professional camera with a
    completely plain unmarked matte black lens barrel on a tripod at dusk,
    absolutely no markings, no logos, no letters and no numbers anywhere on
    the camera, the exposure slowly changing so the scene alternates
    between revealing deep shadow detail with a blown-out bright sky and
    revealing sky detail with crushed black shadows, no people, no text".
    v1 was rejected: its lens barrel carried legible focal-length markings
    (kept as clips/beat2-v1-lens-markings.mp4, unused). v2 is a silhouette
    shot; only faint illegible barrel ticks remain in deep shadow.
    text-baked: effectively no (nothing readable).
  - beats 3–6 (programmatic, `make_clips.py`, PIL/numpy, math-plotted —
    never generated; stills in `stills/`):
    - beat3: gamma curves y=x^γ for γ = 1.0 (grey), 2.2 (orange), 2.4 (red)
      and the encode curve x^(1/2.2) (cyan), all pinned at (0,0) and (1,1).
    - beat4: bit allocation — two 16-step wedges shown through a gamma-2.2
      display response: linear encoding (dark steps crush together, bright
      steps jump) vs gamma encoding (steps spread evenly).
    - beat5: BT.1886 — the single γ=2.4 power law (bold orange) over a
      faint linear diagonal, with a smooth shadow-rich gradient wedge.
    - beat6: tone mapping — one wide-range "scene" strip three ways:
      linear + clip (highlights slam to flat white, detail erased), plain
      gamma, and a filmic S-curve (highlights roll off, detail survives).
  - Beat → clip assignment: 1→beat1 … 6→beat6 (identity).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Regenerable from
  script.md; archived because voice renders vary slightly.
- Series assets (shared, in `../../episode/`): sting MP4s (48k versions),
  cover `../../cover-page-image.png`.

## Build (build.py)
Same pipeline as Episodes 1–5 (study copies: episodes/ep1-intro/,
episodes/ep3-hsv/):
1. Per beat: loop the clip to the narration length, narration slowed
   (atempo 0.92), stereo 48 kHz → `out/seg/segN.mp4` (1280x720).
2. Concat → `out/ep6-dynamic-range-episode-landscape.mp4`; sting + 2.5 s
   title card prepended → `-with-intro.mp4`; + outro → `-with-intro-outro.mp4`.
3. Portrait (owner correction, Nov 25, 2026 — NEW pattern): NO persistent
   panel. Each beat's portrait-native visual fills the full 720x1280 frame
   (beats 1–2 generated video in `clips/portrait/`; beats 3–6 native
   portrait diagram renders from `make_portrait_clips.py`), the topic
   header overlays the first ~2.9 s, and burned-in captions (.ass, word
   share, from `panels.py` — panels.py now serves captions only; its old
   panel PNGs are unused legacy) are burned in →
   `out/ep6-dynamic-range-episode-portrait-native.mp4` and its
   `-with-intro` / `-with-intro-outro` versions.
4. Title card: EP_LABEL "EPISODE 6", EP_TITLE "Dynamic Range, Transfer
   Function and Tone Mapping" over the blurred darkened cover.

## Panels (one idea per beat)
1. Stops bars: sunset scene 14 stops vs display 8 stops; "one stop = light × 2".
2. Dynamic range compression: 14-stop scene bar squeezed to an 8-stop
   display bar; badly = crushed + blown out.
3. The formula Vout = A · Vin^γ + mini gamma-curve plot (γ = 1.0/2.2/2.4 +
   encode curve); black and white stay pinned.
4. Perception: fine steps visible in shadow, same steps vanish in bright
   light; gamma spends bits where eyes notice.
5. BT.1886 large + γ=2.4 mini curve; the SDR display reference, the old
   CRT's answer, kept.
6. Clip vs shoulder: hard-clip line (red) vs S-curve shoulder (orange);
   highlight headroom kept.

## Subtitles (make_subtitles.py)
- `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`,
  `script.zh.md`, `script.pa.md` — machine drafts, sentence-aligned 1:1
  with the English (39 sentences), glossary renderings for core terms
  (display/screen, banding); gamma / tone mapping / stops kept as loanwords
  where usage does (fr/es/it/pt "stops", pa technical loanwords per the
  glossary notes). Each headed "Machine draft — native review recommended
  before publishing."
- `subtitles/ep6-dynamic-range.<lang>.srt` for en/fr/es/it/pt/zh/pa —
  one cue per sentence, word-share timing within each beat, beat offsets
  from the final segment durations, timed to the plain episode.
- Punjabi has no TTS by design; its subtitle track is the primary
  localization.

## Completion (Nov 26, 2026 — finished by a follow-up worker after the
original worker was terminated mid-task)
- REUSED as-is: source.md, script.md, all narration audio (Helio, atempo
  0.92 in build), generated clips beats 1–2 (landscape + portrait),
  make_clips.py / make_portrait_clips.py / make_subtitles.py logic,
  build.py (already adapted to the new portrait pattern + topic headers),
  panels.py captions.
- REWORKED: (1) portrait clips for beats 3–6 did not exist — rendered by
  running the previous worker's `make_portrait_clips.py` (native 720x1280
  animated diagrams, full-frame pattern). (2) Landscape beat 3 legend was
  clipped at the right frame edge ("γ = 1.0 (lin…") — labels shortened to
  "γ = 1.0" / "encode 1/2.2" and beats 3–6 re-rendered. (3) Landscape
  beat 5 "Vin" axis label overlapped the ramp caption — moved to the
  right of the plot.
- BUILT: `python3 build.py` → all 6 outputs in `out/`. Plain episode
  runtime 170.22 s (2:50) both orientations; with-intro 178.76 s;
  with-intro-outro 184.76 s. Segment durations: 28.47 / 27.33 / 27.47 /
  32.10 / 26.90 / 27.93 s.
- SUBTITLES: `python3 make_subtitles.py` → script.fr/es/it/pt/zh/pa.md +
  7 SRTs, 39 cues each (identical counts), last cue ends at exactly
  170.200 s in every language.
- MAC SYNC: PENDING — attempted Nov 26, 2026; the Mac (Francois's
  MacBook Pro) went offline mid-sync (files.mkdir returned node_offline
  twice, no wake path). No files were copied. Retry the sync of this
  whole folder (minus title_frames_*, out/seg, out/pseg, __pycache__,
  .thumbnails, raw media-generation-* files) to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep6-dynamic-range/
  when the Mac is back online. No file exceeds 50 MB, so no splitting
  is needed.

## Verification (Nov 26, 2026)
- Every `out/` file: video duration == audio duration within 0.03 s;
  audio stereo (2 ch) 48 kHz everywhere; 1280x720 / 720x1280.
- Volumedetect, 20 s windows, landscape with-intro-outro: no silent
  windows — sting/title window mean −19.9 dB, narration windows −30.7 to
  −32.3 dB, outro window −17.3 dB (title card itself is silent by design,
  inside the first window).
- Frame grabs viewed (verify/final/): topic headers appear at beat
  starts in both orientations ("Gamma Correction", "ITU-R BT.1886",
  "Tone Mapping"); landscape beat 3 grabbed twice ~5 s apart shows the
  diagram animating (curves traced → all four curves + travelling marker
  with live Vin/Vout readout, legend fully readable after the fix);
  beat 5 grabbed mid-γ-morph (γ = 1.45, ramp re-decoding, Vin label
  clear of the caption); portrait beat 6 shows header at beat start,
  then the tone-map visual filling the full frame with burned-in
  captions and NO persistent panel.
- Visual-rule compliance: (1) concept beats 3–6 are animated diagrams
  (curves traced, γ morphing, bit-depth requantizing, S-curve reshaping)
  — compliant; beats 1–2 are generated video (sunset / exposure-changing
  camera), not stills. (2) No Ken Burns anywhere. (3) Programmatic topic
  headers ~2.9 s at every beat start, both orientations, inside beat
  durations. (4) All diagram text is programmatic PIL; generated clips
  are text-free. (5) Portrait = new full-frame pattern, no standing
  panel.

## Known issues / source quality
- Source quality: the source section is solid reference material (dynamic
  range, gamma/BT.1886, tone mapping, highlight headroom) — no thin spots;
  Episode 5's OETF/EOTF definitions are referenced, not re-taught, per the
  series plan.
- Beat 2 clip: v1 rejected for legible lens-barrel numbers; v2 (used) is a
  dusk silhouette with no readable text — faint illegible barrel ticks in
  deep shadow only.
- Beat 4 still: two adjacent mid-grey steps in each wedge can read as one
  wider block at small sizes; the crush-vs-even contrast still reads
  clearly.
- Beat 5 narration says "two point four" for γ=2.4 and spells BT.1886 out
  for TTS; captions/panels show BT.1886 and 2.4.
- Portrait topic header (first ~2.9 s) briefly overlaps the portrait
  diagrams' own top title text on beats whose diagram title sits at the
  top of the frame. (Beats 4 and 6 fixed Nov 26 — see QA fixes below;
  the note above describes the pre-fix state.)
- panels/beatN.png are legacy artefacts of the old portrait panel design
  (regenerated on panels.py import, unused by the current build).

## QA fixes (Nov 26, 2026 — independent frame audit rework)
Audit evidence: `~/workspace/qa-audit/sheet_ep6-dynamic-range.png`.
Beats 3, 5, 6 visuals passed as-is; narration, audio, script and
subtitles are unchanged (39 cues × 7 languages, last cue 170.200 s).
Segment durations unchanged: 28.47 / 27.33 / 27.47 / 32.10 / 26.90 /
27.93 s; plain episode 170.22 s both orientations.

- BEAT 1 (was: generated sunset video — the counting was never shown):
  replaced in both orientations with a programmatic animated stops
  counter (`frame1` in make_clips.py / make_portrait_clips.py), timed
  to the full narration segment (clips now 29 s, cut by build.py at the
  segment length, never looped). A 0→15 stops ruler with a doubling
  gradient bar; a marker + readout ("N STOPS" / "light × 2^N") sweep in
  sync with the narration cues: 1 stop = ×2 (8.9 s), 2 stops = ×4
  (11.5 s), fast sweep to 10 stops = ×1,024 ≈ 1000× (13.7–15.9 s),
  then past 14 into the outlined "14+" zone for the sunset line
  (marker lands at 14.6, readout switches to "14+ STOPS"), and a 0→14
  bracket for the closing "that gap" line (22.6 s). Topic header kept.
  The generated sunset clips remain archived alongside
  (media-generation-* files, now unused).
- BEAT 2 (was: generated camera clip — the squeeze was asserted, not
  shown): replaced in both orientations with a programmatic squeeze
  demonstration (`frame2` in both clip scripts; clips now 28 s).
  A 14-stop scene ramp (log gradient with fine detail stripes) is
  shown captured; below, the display ramp starts as a copy, then
  squeezes 14 → 8 stops during the "range has to shrink" line
  (display stop = clamp((scene − lo)·m, 0, 8); lo 0→2.5, m 1→0.889):
  the shadow end goes flat black, the highlight end flat white,
  mid-tones compress. "DYNAMIC RANGE COMPRESSION" appears as the
  narration names it (16.9 s); at 19.7 s the crushed / compressed /
  clipped zones are bracketed and labelled ("SHADOWS CRUSHED → flat
  black", "MID-TONES COMPRESSED", "HIGHLIGHTS CLIPPED → flat white");
  at 24.5 s the centre line switches to "done well: everything
  survives — just closer together". Topic header kept.
- NIT — header chips on beats 4 and 6 overlapped the diagrams' own
  top labels for the first ~3 s: build.py's make_header now takes
  per-beat offsets (HDR_POS), visuals otherwise unchanged. Landscape
  beat 4: smaller chip at top-right, below the "BIT DEPTH" title
  (y0=99, h=68, fs=30). Landscape beat 6: smaller chip centred in the
  empty band between the scene strip and the curve plot (y0=312).
  Portrait beat 4: chip in the empty band between the "levels" line
  and the LINEAR label (y0=202, h=70). Portrait beat 6: chip in the
  empty band between the scene strip and the curve plot (y0=496,
  h=68). Beats 1, 2, 3, 5 keep the default centred top chip.
- BUILD NOTE: the monolithic `python3 build.py` run was killed by the
  runtime (SIGTERM ~50 min in, after landscape segments + plain
  landscape were rebuilt); the remaining steps (portrait segs 4–6,
  concats, titles, sting versions, and later seg/pseg 1 and landscape
  seg 4/6 after the header re-fix) were completed with a resume script
  mirroring build.py's ffmpeg commands exactly. build.py remains the
  canonical from-scratch build.
- RE-VERIFICATION (Nov 26, after fixes): all 6 outputs — plain
  170.221 s, with-intro 178.756 s, with-intro-outro 184.756 s, both
  orientations; audio stereo (2 ch) AAC 48 kHz everywhere.
  Volumedetect, 20 s windows, landscape with-intro-outro: no silent
  windows — sting/title window −19.9 dB, narration windows −30.7 to
  −32.3 dB, outro window −17.3 dB (matches pre-fix verification).
  Frame grabs viewed (verify/qa/): beat 1 landscape at 10 s / 15 s /
  21 s (counter animating: 0 stops ×1 → 7 stops ×139 mid-sweep →
  "14+ STOPS ×24,834" with marker past 14); beat 1 portrait at 15 s;
  beat 2 landscape + portrait with zones labelled (flat black / flat
  white ends, detail visibly squeezed in mid-tones); beat 4 and 6
  starts in both orientations — header chips fully clear of the
  diagrams' titles, curves and labels.
- MAC SYNC: DONE Nov 26, 2026 — the Mac came back online and the
  whole folder (112 files, same scope as the pending-sync note in the
  completion section above: minus title_frames_*, out/seg, out/pseg,
  __pycache__, .thumbnails, raw media-generation-* files) was copied
  to /Users/fcoulombe/src/ColorScienceBook/episodes/ep6-dynamic-range/;
  every files.write byte count matched the VM file size. This also
  clears the earlier pending sync of the whole episode folder.

## Doc addition (Nov 26, 2026)
The Google Doc's "Color Fundamental" tab gained a new section, "The toe and the shoulder" (Heading 2, right after the tone mapping material / Highlight_headroom link, before the "Episode 7: Light and Perception" heading): filmic S-curve anatomy — toe compresses shadows, shoulder rolls off highlights, straight middle — and how the bends let extra stops be squeezed in instead of clipped. Added at the user's request; the Ep6 episode is being updated with a matching beat 7 (narration + animated curve diagram).

## Beat 7 added (Nov 26, 2026) — The toe and the shoulder
At the user's request (companion to the new "The toe and the shoulder"
section added to the Google Doc's "Color Fundamental" tab). Beat 6 named
the highlight roll-off without naming it; beat 7 now names the shoulder
and the toe, and explains reaching more stops by squeezing the extra
stops into the bends instead of clipping them.
- script.md: "## Beat 7 — The toe and the shoulder" appended (124 words).
- Narration: audio-umbrella/beat7.mp3, Rueful Umbrella, 45.84 s raw
  (segment 49.83 s at atempo 0.92). Dragged-take check PASS: ~162 wpm in
  family with beats 1-6, no silence >= 1.0 s at -40 dB. No re-record.
- Visual: NO generated clip. Programmatic animated diagram rendered by
  make_beat7_diagram.py (PIL frames -> ffmpeg): a straight line hard-
  clipping (stops 0-3 crushed to black, 11-14 slammed to white, red
  "CLIPPED" tags) morphs into a filmic S-curve; the stop markers spread
  back into the toe/shoulder bends, labels "toe"/"shoulder" fade in,
  caption "scene: 14 stops -> display: 8 stops" + "the extra stops are
  squeezed in — not clipped". Movement is the diagram itself; rendered
  at the full segment length (50.33 s incl. 0.5 s headroom) so the build
  never loops it. clips/beat7.mp4 (1280x720, 402,874 B) and
  clips/portrait/beat7.mp4 (720x1280, 408,580 B), h264 30 fps.
- Wiring: build_umbrella.py NBEATS 6->7, BEAT_CLIP +7, HEADERS +"The Toe
  and the Shoulder" (topic title only, no beat numbering on screen);
  panels.py TITLES/NARR + panel7 (static S-curve panel, same style as
  panel6), so panels/beat7.ass captions generate in the build.
- Subtitles: make_subtitles.py beat-7 lists added in all 7 languages
  (9 sentences each, film terms: fr pied/epaule, es pie/hombro, it
  piede/spalla, pt pe/ombro, zh趾部/肩部, pa ਟੋ/ਸ਼ੋਲਡਰ loanwords);
  seg_durs range and the beat-count assert moved to 7. Re-run: 48 cues
  per language (was 39), segment durations [30.07, 27.77, 28.00, 33.83,
  30.30, 28.83, 49.83], total 228.64 s; script.<lang>.md regenerated.
- Verification (full VM build, build_umbrella.py): plain cuts 228.664 s
  landscape / 228.689 s portrait (was 178.954 s; +49.83 s beat exactly
  the new segment within per-segment rounding). Video vs audio duration
  within 0.03 s both orientations; stereo 48 kHz; no silence >= 1.2 s
  in the beat-7 window; frame grabs confirm the header chip ("The Toe
  and the Shoulder"), the clipped-line phase, the settled S-curve with
  toe/shoulder labels, and burned-in portrait captions.
- Mac sync: all 14 changed/created inputs written byte-verified
  (script.md, build_umbrella.py, panels.py, make_subtitles.py,
  make_beat7_diagram.py, audio-umbrella/beat7.mp3, clips/beat7.mp4,
  clips/portrait/beat7.mp4, script.{fr,es,it,pt,zh,pa}.md). Local
  rebuild: python3 build_all.py ep6 (join_umbrella picks the new plain
  cuts up; intro cards unchanged).

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 64 on-screen strings (panels.py + make_clips.py + make_portrait_clips.py + make_beat7_diagram.py); clips re-rendered (landscape + portrait + beat 7 diagram). Sources fixed only; plain cuts/joins rebuild via the local build_all.

- Progressive-reveal removal (Nov 27, 2026, visual standard 12 — owner
  approved applying the Ep16 treatment series-wide): audit of
  make_clips.py (~11 timed appearances) + make_portrait_clips.py (~12)
  + make_beat7_diagram.py, classified withheld-content vs genuine
  demonstration, both orientations fixed identically:
  - Beat 1: (a) gradient bar was masked by a 2.5 s left-to-right reveal
    and the gap bracket + "That gap is the range..." caption appeared
    only at 22.6 s -> both present from frame 1. (b) kept: the stops
    counter, Light-x readout, moving marker and phase line — the
    demonstration itself, narration-synced as before.
  - Beat 2: (a) scene ramp reveal mask removed; display ramp was
    withheld until 6.4 s behind a "No camera..." placeholder -> shown
    from frame 1 in its identity state (top stops clipped, the honest
    "before"); "DYNAMIC RANGE COMPRESSION" term line (was 16.9 s) and
    the SHADOWS CRUSHED / MID-TONES COMPRESSED / HIGHLIGHTS CLIPPED zone
    labels (was 19.7 s) present from frame 1; the closing "Done well"
    line still swaps in as emphasis at the final sentence. (b) kept:
    the squeeze morph, narration-tuned as before. New: highlight ring
    follows the narration (scene -> display -> term -> zones -> display).
  - Beat 3: (a) the four gamma curves traced in sequence (0.6-6.0 s)
    with each legend label appearing only when its trace finished, and
    the Vin/Vout readout appearing at 6 s -> all curves, full legend
    and the formula present from frame 1. (b) demonstration kept in
    Ep16 form: a marker sweeps the gamma=2.2 curve with live Vin/Vout
    readouts during the "Raise the power" sentence, then parks at the
    endpoint with its final readout. Highlight ring: plot <-> formula.
  - Beat 4: nothing was withheld (labels, captions, both wedges always
    drawn) — timing fix only: the free-running 8->4->8 bit cycle on
    the 10 s loop is now narration-timed (8 bits until the "spends the
    limited bits" sentence, morphing to 4 across it, held at 4 while
    the shadows "fall apart into visible bands"); rings on the gamma
    wedge for that sentence, the linear wedge for the last.
  - Beat 5: (a) the BT.1886 identification block existed only while
    gamma sat at 2.4 (4.0-8.5 s of each loop) -> present from frame 1,
    now stating "gamma = 2.4" in the static text. (b) the gamma morph
    is narration-timed (1.0 held through the opening sentence, -> 2.2
    across "transfer function of the SDR world", -> 2.4 across the
    BT.1886 sentence) and parks at 2.4 — the old return morph (loop
    continuity) is gone; ring on the text block for the BT.1886 sentence.
  - Beat 6: nothing static was withheld — timing fix only: the
    tone-mapping morph was free-running and reversed at 8 s for the
    loop; it now starts on the "maps a scene" sentence, completes by
    the end of the "preserve the detail" sentence and parks
    tone-mapped; headroom bar + "detail kept" readout follow it and
    park at 100%; ring on the headroom panel for the headroom sentence.
    The LINEAR + CLIP / TONE MAPPED title remains a live state label.
  - Beat 7 (make_beat7_diagram.py): (a) "Toe" / "Shoulder" labels
    faded in at 55-75% and the caption "The extra stops are squeezed
    in — not clipped" appeared after 60% -> both present from frame 1.
    (b) kept: the straight-line -> S-curve bend (the demonstration);
    the red CLIPPED tags still fade as the bend lands (state annotation
    of the straight-line phase).
  - Rendering: all beats now render at native 30 fps at FULL segment
    length (+ 0.5 s headroom) in both orientations — beats 3-6 were
    10 s clips looped by the build; nothing loops anymore. Narration,
    script and subtitles unchanged.
  - Verification (full VM build, build_umbrella.py): plain cuts
    228.684 s landscape / 228.697 s portrait (previous build 228.664 /
    228.689 — the <=0.02 s delta is per-segment frame/AAC rounding, the
    same class documented on Ep8; segment durations are audio-driven
    and unchanged, subtitle timings unaffected). Stereo 48 kHz both.
    Start/mid/end frame grabs from the BUILT plains for every beat in
    both orientations (verify/std12/built/, 42 frames) confirm every
    page is fully readable from the first frame, rings sit on the
    narration's current element, and the demonstrations land in their
    parked final states.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=921 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged. NOTE: y=921 is 1 px past the nominal y=920 line because this episode's title wraps to two lines; still 359 px above the frame bottom and 59 px clear of the UI-zone boundary (y=980). Left as measured — tightening it means changing the shared card tool, which would shift Ep1/Ep2's shipped cards.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 475-557, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 327.5° (accent lands at ~355.8° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (327.5°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 28, 2026 (beat-4 linear/gamma ramp math — owner flagged from a screenshot: "gamma has mid grey at 50% whereas linear is more like below — gamma is a perceptual mid tone"; he was right, the two bars' characters were effectively swapped): frame4 in make_clips.py and its mirror in make_portrait_clips.py treated the x-axis as code fraction in the linear bar but as light in the gamma bar, and neither bar was display-faithful. Fixed at the source in both files with one model, stated in a comment at the code: x = code fraction c in BOTH bars; quantize the code first (cq = floor(c·q)/q, q = levels−1); the pixel written is the one whose displayed light (pixel^2.2) equals the light the code represents. LINEAR: code c represents light c → pixel = cq^(1/2.2) (perceptual mid-grey, light ≈ 0.184, sits at c ≈ 0.18; pixel at c=0.5 ≈ 186). GAMMA: code c represents light c^2.2 → pixel = cq (mid-grey at c ≈ 0.46–0.50; pixel at c=0.5 ≈ 127). Everything else in frame4 unchanged: bits_at(t) 8→4 morph timing, step structure, labels, captions (both already correct for the fixed visuals), rings, geometry. clips/beat4.mp4 + clips/portrait/beat4.mp4 regenerated with the episode's own generators (beat 4 only; durations unchanged, 34.33 s each). Verified by measurement on extracted frames (verify-gammafix/), both orientations identical: 8-bit frame — gamma midpoint 126 (target 127±6), linear midpoint 185 (186±8), linear at 18% across 115 (118±10, the L*50 point); 4-bit frame — values match exact 4-bit predictions (gamma mid 118 = code 7/15, linear mid 180, linear @18% 102 = code 2/15) and step plateaus collapse from ~74 to ~15 (landscape gamma row), coarser in both bars. Series-wide sweep: no other episode draws this ramp pair (Ep14's "shadows crushed" is limited/full-range text, a false positive); Ep6 beats 1/2/5/6 power math is stops/transfer-curve/tone-mapping on its own axes and was left untouched. Lesson added to Context.md. REBUILD: clip durations are unchanged and build_umbrella.py skips duration-matched cached segments, so a CLEAN is mandatory — `python3 clean_all.py ep6-dynamic-range` then build_all.py for ep6-dynamic-range.

## Nov 28, 2026 — white rectangle (ring) retired series-wide
Owner ruling (Nov 28, 2026), following the Ep14 fix: "the problem with the white rectangle is when it doesn't match what the narrator is saying. it's sometime ok but more often than not, it's not in sync and makes the whole thing confusing. so maybe just get rid of it." ring() is deleted at the source in this episode's clip scripts (make_clips.py + make_portrait_clips.py) — call sites, the ring-only box tables and the ring() definition. Pages render exactly as before minus the rectangle: no replacement emphasis, no re-timing. The timing windows were KEPT — they also drive real demos (frame2's closing-line swap, frame3's marker sweep, and the bits_at / gamma_at / s_at states); only the ring selection and drawing were removed, with the dead box tables. Clips regenerated on the VM and verified against pre-change baseline frames sampled at 5 timestamps per beat: 60 frames compared (7 beats x 2 orientations, beat 7 is the generated camera clip in both), 20 pixel-identical, the rest differ only by the ring stroke — max 2.32% of pixels (land beat 4 at 25.4 s, visually confirmed: the orange ring around the GAMMA ENCODING block is gone, page otherwise identical). Owner rebuild: clean_all + build_all (clip change — clean is mandatory).

- Nov 29, 2026 (beat-7 photo demo — owner's idea: he called the S-curve page "excellent" and asked for a real image with very dark and very bright zones where bending the toe and shoulder reveals detail that was invisible): make_beat7_diagram.py now renders beat 7 in two phases. PHASE A (0–30.7 s) is the existing curve-anatomy page, pixel-identical (same frame() code, same morph timing). At 30.7–31.5 s a 0.8 s crossfade lands on PHASE B, a photo demo built on stills/tonemap-scene.png (generated for this beat: dim room, bookshelf/sofa/plants in deep shadow, large window with buildings/sky/clouds). Scene data = the photo run through the INVERSE of this episode's own filmic curve (per channel, 4096-level LUTs), so the fully bent mapping reproduces the photograph exactly and only the mapping ever changes — never the underlying data. Phases timed to ASR word onsets in segment time: demo opens on "And this is how you reach more stops" (30.5 s) in the straight-line state (59% of pixels crushed to black, 17% clipped to white; red SHADOWS CRUSHED / HIGHLIGHTS CLIPPED tags on the photo, CLIPPED tags on the curve inset); the TOE bends 37.2–39.8 s on "squeezed into the toe" and the room emerges; the SHOULDER bends 39.9–42.9 s on "and the shoulder, several stops of highlight folded into the roll-off" and the view outside emerges; settled full filmic from ~43 s for "They carry less separation than mid-tones, but they survive." The curve inset beside the photo is the same curve family with independent toe/shoulder bend amounts (blend factor travels across the mid-tones), stop dots tracking per region (toe dots keyed to the toe bend, shoulder dots to the shoulder bend). Portrait layout: photo upper, stops line + closing footer stacked above the curve, ALL demo content ends by y=864 — deliberately clear of the MarginV-330 caption box, whose two-line reach (~y 878) covers phase A's own in-clip lines at y 931 in the shipped design (noted, not changed — phase A is untouched). No narration, script, subtitle or duration changes: clips re-rendered full-length true 30 fps (50.33 s), seg7/pseg7 verified 49.833 s in a full VM build_umbrella build, plains 232.675/232.688 s — identical to the SDR-fix build. Frame-uniqueness check on the built segments: 0 identical consecutive pairs in the phase-A bend, crossfade and shoulder-bend windows; 3/89 at the toe ease-in (sub-level steps); static holds identical or within ±6-level x264 MB-tree noise (mean 0.0001). Phase frames (curve page / crushed / toe-mid / shoulder-mid / settled, both orientations) in verify-tonemap-demo/. The previous diagram-only clips are kept as clips/beat7-diagram.bak.mp4 + clips/portrait/beat7-diagram.bak.mp4. Owner rebuild: clean_all + build_all ep6-dynamic-range (the same clean build also covers the Nov 29 SDR fix if not yet run — one build settles both).

- Nov 30, 2026 (Portuguese dub recorded — Adoring Flower): full Ep6 Portuguese dub recorded with Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k), the delegated Portuguese voice pick (Nov 30, 2026; audition #6 — the only candidate whose audition fit, 0.947, sat inside the comfort band, while the entire male bench fit 1.164–1.323; see ep1-intro/dub-pt/casting-pt.md), replicating the Ep1–Ep5 dub-pt pipeline end to end. Spoken script in dub-pt/spoken-script.pt.md (adapted from script.pt.md: acronyms as spaced letter names — "S D R", "C R T"; BT.1886 spoken in full as "B T mil oitocentos e oitenta e seis"; em dashes to colons/commas; all other numbers already in words in the source), per-beat texts in dub-pt/texts/, raw takes in dub-pt/raw/, atempo fits in dub-pt/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-pt/fitted/. QC: faster-whisper (small, pt) sentence-exact on all 7 beats (14 stops, 8/9 stops, BT.1886 and gama 2,4 verified value-exact; no repetition loops, no dropped sentences), no silences >0.81 s, exact voice ID on every take. Tempo fits (PT raw / EN raw): beat1 1.012, beat2 1.086, beat3 0.990, beat4 1.033, beat5 1.006, beat6 1.089, beat7 1.043 — all inside the 0.85–1.15 comfort band; two TTS speed rescues (first takes kept as .bak in dub-pt/raw/): beat3 first take fit 1.190, re-recorded at speed 108; beat5 first take fit 1.182, re-recorded at speed 107. Studio track: dub-pt/ep6-dynamic-range-portuguese-audio-track.m4a (AAC 128k, 48 kHz stereo, language por), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.475 s tail — 249.700 s, exactly the published final's duration; 3,914,540 B; integrated −15.92 LUFS incl. sting, spot ASR confirms beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (French dub recorded — Savvy Trinket): full Ep6 French dub recorded with Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k), the owner's French voice pick (Nov 27, 2026; see ep1-intro/dub-fr/casting-fr.md), replicating the Ep1–Ep5 dub-fr pipeline end to end. Spoken script in dub-fr/spoken-script.fr.md (adapted from script.fr.md: acronyms as spaced letter names — "S D R", "C R T"; BT.1886 spoken in full as "B T mille huit cent quatre-vingt-six"; em dashes to colons/commas; all other numbers already in words in the source; beat 2 carries the SDR-qualified wording of the corrected English narration), per-beat texts in dub-fr/texts/, raw takes in dub-fr/raw/, atempo fits in dub-fr/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-fr/fitted/. QC: faster-whisper (small, fr) sentence-exact on all 7 beats (14 stops, 8/9 stops, BT.1886 and gamma 2,4 verified value-exact; no repetition loops, no dropped sentences), no silences >0.7 s, exact voice ID on every take. Tempo fits (FR raw / EN raw): beat1 1.011, beat2 1.088, beat3 1.089, beat4 0.921, beat5 0.955, beat6 1.037, beat7 1.054 — all inside the 0.85–1.15 comfort band; four TTS speed rescues (first takes kept as .bak in dub-fr/raw/): beat1 first take fit 1.168, re-recorded at speed 110; beat4 first take fit 1.163, re-recorded at speed 110; beat5 first take fit 1.298, re-recorded at speed 125; beat6 first take fit 1.163, re-recorded at speed 110. Studio track: dub-fr/ep6-dynamic-range-french-audio-track.m4a (AAC 128k, 48 kHz stereo, language fra), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.057 s tail — 249.700 s, exactly the published final's duration; 3,921,633 B; integrated −15.93 LUFS incl. sting, spot ASR confirms beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Spanish dub recorded — Determined Lighthouse): full Ep6 Spanish dub recorded with Determined Lighthouse (avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k), the owner's Spanish voice pick (Nov 29, 2026; see ep1-intro/dub-es/casting-es.md), replicating the Ep1–Ep5 dub-es pipeline end to end. Spoken script in dub-es/spoken-script.es.md (adapted from script.es.md: acronyms as spaced letter names — "S D R", "C R T", "B T"; BT.1886 spoken in full as "B T mil ochocientos ochenta y seis", mirroring the English "B T eighteen eighty-six"; numbers already in words in the source; neutral tú register; beat 2 carries the SDR-qualified wording of the corrected English narration), per-beat texts in dub-es/texts/, raw takes in dub-es/raw/, atempo fits in dub-es/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-es/fitted/. QC: faster-whisper (small, es) sentence-exact on all 7 beats after repair (14 pasos, 8/9 pasos, BT.1886 and gamma 2,4 verified value-exact; no repetition loops, no dropped sentences; verification notes appended to dub-es/asr-raw.log), no silences >0.83 s, exact voice ID on every take. Tempo fits (ES raw / EN raw): beat1 1.101, beat2 1.104, beat3 1.107, beat4 1.081, beat5 1.015, beat6 1.138, beat7 1.052 — all inside the 0.85–1.15 comfort band. Rescues (rejected takes kept as .bak in dub-es/raw/): beat1 first take fit 1.160, a speed-110 take then garbled "Esa brecha", settled at speed 105 (fit 1.101, clean); beat5 first take fit 1.188, re-recorded at speed 113 (fit 1.015). One repair: beat 6's final sentence — this voice renders the un-punctuated "recortarla plana" as "recortar la plana" on every take (full takes at speeds 95/100/103 all show it, as does the isolated sentence), so the sentence was re-recorded with comma punctuation ("recortarla, plana, al blanco", wording unchanged) and spliced into the speed-103 take at 20.94 s (pieces in dub-es/raw/beat6-sentences/, full takes kept as .bak); the spliced beat ASRs sentence-exact. Studio track: dub-es/ep6-dynamic-range-spanish-audio-track.m4a (AAC 128k, 48 kHz stereo, language spa), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.446 s tail — 249.700 s, exactly the published final's duration; 3,913,826 B; integrated −15.94 LUFS incl. sting, spot ASR confirms beat 5 and the repaired beat-6 sentence in their windows. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Italian dub recorded — Affectionate Suitcase): full Ep6 Italian dub recorded with Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), the owner's delegated Italian voice pick (Nov 30, 2026; audition #1 — see ep1-intro/dub-it/casting-it.md), replicating the Ep1–Ep5 dub-it pipeline end to end. Spoken script in dub-it/spoken-script.it.md (adapted from script.it.md: acronyms as spaced letter names — "S D R", "C R T"; BT.1886 spoken in full as "B T milleottocentottantasei", mirroring the English "B T eighteen eighty-six"; em dashes to colons/commas; all other numbers already in words in the source; beat 2 carries the SDR-qualified wording of the corrected English narration), per-beat texts in dub-it/texts/, raw takes in dub-it/raw/, atempo fits in dub-it/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-it/fitted/. QC: faster-whisper (small, it) sentence-exact on all 7 beats after repair (14 stop, 8/9 stop, BT.1886 e gamma 2,4 verified value-exact; no repetition loops, no dropped sentences; post-assembly spot check appended to dub-it/asr-raw.log), no silences >1.04 s, exact voice ID on every take. Tempo fits (IT raw / EN raw): beat1 1.010, beat2 0.965, beat3 1.095, beat4 1.123, beat5 1.063, beat6 0.998, beat7 0.990 — all inside the 0.85–1.15 comfort band. TTS speed rescues (first takes kept as .bak in dub-it/raw/): beat2 first take fit 1.180, re-recorded at speed 112; beat5 first take fit 1.229, re-recorded at speed 117; beat6 first take fit 1.154, re-recorded at speed 110. Two repairs: beat1's first take trailed into a repetition loop after the final sentence — re-recorded at speed 103, clean. Beat5's closing sentence would not record cleanly in any full take (the speed-117 take slurs "Ogni schermo", the speed-115 take garbles "approssima" and runs sentences together, the speed-112 take garbles "definisce"/"approssima" — all kept as .bak2/.bak3/.bak4), so the beat was rebuilt from the speed-117 take's sentences 1–4 plus a standalone sentence-5 take at speed 110 spliced at 26.0 s (pieces in dub-it/raw/beat5-sentences/), and the spliced beat ASRs sentence-exact. Studio track: dub-it/ep6-dynamic-range-italian-audio-track.m4a (AAC 128k, 48 kHz stereo, language ita), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.421 s tail — 249.700 s, exactly the published final's duration; 3,915,529 B; integrated −15.91 LUFS incl. sting, spot ASR confirms the repaired beat 5 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Chinese dub recorded — Deliberate Pillar): full Ep6 Chinese (Simplified, Mandarin) dub recorded with Deliberate Pillar (avocado_v2:vd2_exacting_pillar), the delegated Chinese voice pick (Nov 30, 2026; see ep1-intro/dub-zh/casting-zh.md), replicating the Ep1–Ep5 dub-zh pipeline end to end. Spoken script in dub-zh/spoken-script.zh.md (adapted from script.zh.md: Simplified Chinese used as written — Latin tokens stay as Latin tokens, "SDR", "BT.1886", "CRT", "V"; NO spaced-letter respelling, unlike FR/ES; numbers in words as in the source; beat 2 carries the SDR-qualified wording of the corrected English narration), per-beat texts in dub-zh/texts/, raw takes in dub-zh/raw/, atempo fits in dub-zh/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-zh/fitted/. QC: faster-whisper (small, zh) sentence-exact on all 7 beats after repair (14 stops, 8/9 stops, BT.1886 and gamma 2.4 verified value by value; verification note appended to dub-zh/asr-raw.log), no silences >1.04 s in the final raws, exact voice ID on every take. Tempo fits (ZH raw / EN raw): beat1 1.084, beat2 1.018, beat3 1.103, beat4 1.101, beat5 1.074, beat6 0.981, beat7 0.923 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 15 ms. This voice derailed heavily on this episode (as on Ep1–Ep5): the first-pass full takes for beats 2, 3 and 5 ran into repetition loops / code-switching (kept as raw/beatN-loop.bak.mp3; full-beat speed-115 re-records derailed too, kept in raw/rescue/), and beats 4 and 6 landed outside the fit band (kept as raw/beatN-prev.bak.mp3). Rescues: beat2 rebuilt from its four 2-sentence groups re-recorded at TTS speed 115 (pieces in raw/beat2-groups/); beat3 rebuilt from sentence takes (S1 @100, the formula sentence S2 clean standalone @110) plus its S3+S4 and S5+S6 groups @110 (pieces in raw/beat3-sentences/, raw/beat3-groups/); beat4 re-recorded @110, beat6 re-recorded @120 (a @115 take and a code-switched @108 take rejected, in raw/rescue/). Beat5 was the deepest rebuild: group/sentence/fragment takes at speeds 112/105/85/115 (pieces in raw/beat5-groups/, raw/beat5-sentences/, raw/beat5-groups/fix/) — "伽马值为二点四。" recorded cleanly only as a standalone fragment @105, and "电子管的响应，" only as a standalone fragment @115, because the voice stopped mid-sentence right after "老式 CRT" at every speed (the @85 take's clean lead, trimmed at 5.46 s, carries the sentence up to that point). NO wording adaptation was needed anywhere: the spoken script is script.zh.md exactly as written. Studio track: dub-zh/ep6-dynamic-range-chinese-audio-track.m4a (AAC 128k, 48 kHz stereo, language zho), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc; this episode has no TAIL_PAD), silent 7.394 s tail — 249.700 s, exactly the published final's duration; 3,908,223 B; integrated −15.91 LUFS incl. sting, spot ASR confirms the repaired beat-5 passage ("参考显示标准 BT.1886 把显示端定义为一条纯粹的幂律，伽马值为 2.4。这个数字并非偶然：它近似于老式 CRT 电子管的响应") in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Dec 2, 2026 (Portuguese split into two tracks — owner decision): Portuguese is now TWO separate subtitle/script tracks, pt-BR and pt-PT. Audit of this episode's existing Portuguese: BRAZILIAN (você address, gerund progressives, "tela"/"arquivo"). The existing files were renamed script.pt-br.md and subtitles/ep6-dynamic-range.pt-br.srt; a new European variant was created by register adaptation (sentence segmentation and SRT cue timestamps preserved exactly): script.pt-pt.md (48 sentences) and subtitles/ep6-dynamic-range.pt-pt.srt (69 cues), plus a Studio-timing staged copy at ~/workspace/translation-rollout/subtitles/ep6-pt-pt.srt, ready to upload as "Portuguese (Portugal)". Pipeline updated: make_subtitles.py now carries PT_BR + PT_PT, and join_umbrella.py embeds 8 mov_text streams (en/es/fr/it/pa/pt-br/pt-pt/zh) in future builds. Dubs unchanged (the published Portuguese dub is the Brazilian text).

- Dec 2, 2026 (European Portuguese dub recorded — Adoring Flower): pt-PT counterpart of the Nov 30 Portuguese dub, recorded from script.pt-pt.md through the new dub-pt-pt/ folder (spoken-script.pt-pt.md, texts/, raw/, fitted/, assemble.py — same pipeline as dub-pt). All beats inside the 0.85–1.15 tempo band; assembled Studio track dub-pt-pt/ep6-dynamic-range-portuguese-portugal-audio-track.m4a matches the published final duration exactly. ASR QC (faster-whisper small, pt) confirms the European text throughout. Staged for the YouTube Studio upload (Portuguese (Portugal) audio track) in ~/workspace/translation-rollout/pt-pt-studio/ — NOT uploaded yet.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 11 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
