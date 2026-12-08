# Episode 9 — What is ITU Recommendations BT Standards? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 make_clips.py` (env `ONLY=3,5` re-renders selected beats),
then `python3 build.py`, then `python3 make_subtitles.py`.

## Inputs
- `source.md` — verbatim manuscript from the author's Google Doc ("Color
  Fundamental" tab, BT standards section incl. the primaries table). Do not edit.
- `script.md` — narration per beat, paraphrased from source.md (never read
  verbatim). 478 words, 7 beats. Spaced/spelled spellings for TTS
  ("B T six oh one", "Rec. seven oh nine", "B T eighteen eighty-six");
  panels.py DISPLAY carries the caption text.
- `clips/beatN.mp4` — 1280x720, 10 s each, ALL programmatic
  (`make_clips.py`, PIL, 15 fps): no generated video was used (0 of the
  8-clip allowance), so nothing is text-baked by a generator and there are
  no people. Chromaticity geometry reuses Episode 5's approach: exact CIE
  1931 spectral locus, xy→RGB fill, primaries/white from the source table.
  - beat1: "BT = BROADCAST TELEVISION" + the four pinned specs
    (resolution / frame rate / primaries / transfer function) appearing in turn.
  - beat2: chromaticity diagram, D65 marker fixed at (0.3127, 0.3290),
    709 triangle draws itself; side labels explain the table.
  - beat3: Rec.601 triangle (625 primaries R 0.640,0.330 / G 0.290,0.600 /
    B 0.150,0.060) + specs (525/60, 625/50, YCbCr 4:2:2) + timeline, 1982 active.
  - beat4: triangle morphs 601 → 709 (G → 0.300,0.600), 1080/1920/16:9,
    "sRGB = same primaries + D65", a 16:9 rectangle grows on screen.
  - beat5: triangle morphs 709 → 2020 with vertex coordinates updating
    live, landing exactly on R 0.708,0.292 / G 0.170,0.797 / B 0.131,0.046;
    timeline, 2012 active.
  - beat6: 2020 triangle held; mini transfer-curve plot traces gamma
    (faint) vs PQ vs HLG — "transfer function changes, gamut does not";
    timeline, 2016 active.
  - beat7: BT.1886 γ=2.4 curve traced over the linear diagonal + CICP
    boxes (PRIMARIES / TRANSFER / MATRIX as code points, AVC·HEVC·VVC·AVIF);
    timeline, 2011 active.
  - Beat → clip assignment: identity (1→1 … 7→7).
- `audio/beatN.mp3` — TTS narration, Helio (avocado_v2:MAI_03), via
  `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03`. Raw durations:
  24.43 / 27.29 / 22.85 / 24.29 / 25.97 / 22.32 / 29.93 s.
- Series assets (shared, in `../../episode/`): sting/outro MP4s (48k
  versions), cover `../../cover-page-image.png`.

## Build (build.py)
Same pipeline as Episodes 1/5/6:
1. Per beat: loop the clip to the narration length (atempo 0.92), stereo
   48 kHz, programmatic topic header overlaid for the first ~2.9 s inside
   the beat → `out/seg/segN.mp4` (1280x720). Headers: "What does BT
   mean?" / "Reading the table: D65 + primaries" / "Rec.601 / BT.601" /
   "Rec.709 / BT.709" / "Rec.2020 / BT.2020" / "Rec.2100 / BT.2100" /
   "BT.1886 / Gamma · H.273 / CICP".
2. Concat → plain landscape; sting + 2.5 s title card (EP_LABEL
   "EPISODE 8", EP_TITLE "What is ITU Recommendations BT Standards?")
   prepended → `-with-intro.mp4`; + outro → `-with-intro-outro.mp4`.
   All joins are -48k stream-copy concats.
3. Portrait (new pattern): NO persistent panel — blurred-pad full-frame
   visual (sharp landscape centred on a blurred, darkened fill), topic
   header briefly at each beat start, burned-in .ass captions (word-share,
   from panels.py) → plain / with-intro / with-intro-outro portrait files.
4. Local build adaptations (documented, output-neutral): ffmpeg encodes
   use `-preset veryfast`, and build.py skips segments/titles whose
   outputs already exist at the expected duration — this let the build
   resume after two runtime restarts on the shared VM without redoing
   finished segments.

## Subtitles (make_subtitles.py)
- `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`,
  `script.zh.md`, `script.pa.md` — machine drafts ("Machine draft —
  native review recommended"), sentence-aligned 1:1 with the English
  (35 sentences), glossary renderings for core terms.
- `subtitles/ep8-bt-standards.<lang>.srt` for en/fr/es/it/pt/zh/pa —
  35 cues each (identical counts, parse-verified), one cue per sentence,
  word-share timing within each beat, plain-episode timing; last cue
  ends at 192.53 s in every language.
- Punjabi has no TTS by design; its subtitle track is the primary localization.

## Verification (Nov 26, 2026)
- All 6 outputs: video duration == audio duration within 0.02 s; audio
  stereo (2 ch) 48 kHz everywhere; 1280x720 / 720x1280. Plain runtime
  192.55 s (3:13) both orientations; with-intro 201.09 s;
  with-intro-outro 207.09 s. Segment durations: 26.57 / 29.67 / 24.87 /
  26.40 / 28.23 / 24.27 / 32.53 s.
- Volumedetect, 20 s windows, landscape with-intro-outro: no silent
  windows (sting/title window −19.9 dB, narration −30.4 to −33.0 dB,
  outro window −17.0 dB; the title card itself is silent by design,
  inside the first window).
- Frame grabs viewed (verify/): beat 3 header "Rec.601 / BT.601" over
  the drawing triangle (landscape); beat 5 morph grabbed ~5 s apart —
  63% (G at 0.217,0.726) → 100% (G at exactly 0.170,0.797; R 0.708,0.292;
  B 0.131,0.046), D65 fixed; beat 7 γ=2.4 curve fully traced + CICP
  boxes; portrait beat 7 shows the header briefly, the visual filling
  the frame, burned-in captions, and no persistent panel.
- Fixes applied after first verification pass: beat 7's CICP heading
  ran off the right frame edge ("…don't embec—") — shortened to
  "H.273 / CICP — code points"; the standards timeline's 2011/2012 year
  and 1886/2020 name labels overlapped — offset apart. Beats 3/5/6/7
  re-rendered and the episode rebuilt; durations unchanged, fixes
  re-grabbed and confirmed (verify/*-v2.png).

## Known issues / source quality
- Source quality: the source section is solid reference material with a
  complete primaries table — no thin spots. The Doc's DCI-P3 table row
  is blank; P3 is not covered in this episode (it has its own, Ep 15).
  Rec.601 beat uses the 601-625 primaries for the triangle (the table's
  first row); the 601-525 primaries differ slightly and are not drawn.
- Portrait: for the first ~2.9 s of each beat the topic header appears
  twice — once as the portrait overlay and once inside the centred
  landscape band (whose segment carries the same header). Both are
  legible; cosmetic only, same trade-off as Episodes 1/5's blurred-pad
  pattern.
- Beat 2's side label and the D65 caption sit close to the triangle's
  right edge at some frames; all text stays inside the frame and legible.
- panels/beatN.png are minimal legacy stills (unused by the current build).

## Mac sync
- SYNCED Nov 26, 2026: the Mac (Francois's MacBook Pro) was online and
  the whole episode folder was copied to
  /Users/fcoulombe/src/ColorScienceBook/episodes/ep8-bt-standards/
  (root files, audio/, clips/, subtitles/, headers/, panels/, stills/,
  out/ outputs, verify/), skipping regenerable intermediates
  (frames_anim/, title_frames_*, out/seg, out/pseg, __pycache__,
  build logs). Every files.write returned ok with matching byte counts.
  No file exceeds 50 MB.

## Rework (Nov 26, 2026) — ITU-R introduction + no recited coordinates

Two rounds of owner feedback while reviewing the Umbrella cut:

1. **Beat 1 replaced — "introduce ITU-R Recommendations like Rec.709 and
   Rec.2020 before talking about BT."** New narration (145 words,
   59.95 s raw after trim, segment 65.17 s): meets the ITU / ITU-R
   first, Recommendations as formal series+number documents, the BT
   series, Rec.709 (HDTV) and Rec.2020 (UHDTV, wider gamut) as the
   headline examples; the old beat's payload ("not loose suggestions,
   pins down the numbers") is absorbed into the closing sentences, so
   nothing is lost or duplicated. Header/panel title: "ITU-R
   Recommendations". New visual: `make_beat1_diagram.py` (mirrors
   Ep6's make_beat7_diagram.py) renders `clips/beat1.mp4` at 30 fps to
   the full segment length — document stack + series shelf (BS/BT/M/P/
   S/SM, BT highlighted) crossfading to the CIE 1931 diagram where the
   BT.709 triangle traces, then the BT.2020 triangle traces around it
   (exact source-table primaries, D65 marked); plot base cached at
   `stills/beat1-chroma.png`. Old narration/clip backed up as
   `beat1-pre-itu-intro.bak.mp3` / `beat1-pre-itu-intro.bak.mp4`.
   Narration fix: the TTS take (60.53 s, 143 wpm, healthy) had two
   natural sentence pauses (1.10 s / 1.18 s raw) that the series'
   atempo 0.92 stretch pushed to 1.21 s / 1.29 s in the segment; they
   were trimmed mid-pause to ~0.85 s (cuts at raw 24.37–24.62 and
   50.53–50.86) → 59.95 s raw, longest built pause ≈1.11 s. Untrimmed
   take kept as `beat1-itu-intro-untrimmed.bak.mp3`.
2. **Beats 2 & 5 — "don't just list all the triangle coordinates."**
   Beat 2 narration rewritten ("One picture: the triangle" — header
   updated to match): the standard as a picture on the chromaticity
   map, triangle = gamut, D65 named as the unchanging white point; no
   numbers. Beat 5 narration rewritten: the primaries "push / leap /
   pull" into their corners; no coordinates recited. Beat 2's clip was
   reworked in `make_clips.py` (b2): the triangle is the hero, R/G/B
   letters only, D65 marked and named ("D65 — same in every
   standard"), side panel reframed from the table to the triangle;
   re-rendered at 30 fps (`make_clips.py` FPS 15→30, N 150→300; only
   beat 2 re-rendered). Beat 5's clip is unchanged (its morph already
   shows the jump; note it still draws live coordinate labels — left
   as-is per the change's scope). Old files backed up as
   `beat2.pre-coords.bak.mp3`, `beat5.pre-coords.bak.mp3`,
   `beat2.pre-coords.bak.mp4`. New narration: beat 2 = 30.79 s raw
   (74 words), beat 5 = 22.39 s raw (56 words), both ~145 wpm, no
   silences ≥1.2 s. The four now-dead coordinate replacements were
   removed from panels.py's DISPLAY chain; grep confirms zero
   coordinate strings (either decimal style) in panels.py,
   make_subtitles.py, and all regenerated subtitles/scripts.

Resulting build (verified on the VM, plain cuts): segment durations
65.17 / 33.47 / 25.57 / 28.20 / 24.33 / 26.90 / 38.17 s; plain total
241.80 s landscape / 241.87 s portrait (was 214.02 s in the first
Umbrella build). Video vs audio duration Δ ≤0.018 s both orientations;
stereo 48 kHz throughout; no silences ≥1.2 s in the beat 1/2/5
windows; frame grabs in verify/final-*.png (headers "ITU-R
Recommendations" and "One picture: the triangle", both triangles,
beat 5 mid-morph at 78%, portrait beat-2 captions with the new text).
Subtitles: 39 cues × 7 languages (was 35), last cue ends 241.80 s;
script.<lang>.md regenerated. Beats 3, 4, 6, 7 untouched throughout.
Mac sync: all changed inputs for both reworks (scripts, panels.py,
make_clips.py, make_subtitles.py, make_beat1_diagram.py, narration
beats 1/2/5, clips beats 1/2, stills/beat1-chroma.png, beat 1/2
headers, beat 1/2/5 .ass, 7 SRTs, both new plain cuts, verify stills,
this manifest) copied to the Mac and byte-verified, Nov 26, 2026.
The local build (build_all.py / join) picks everything up from these
inputs; the stale Helio-era with-intro joins in out/ on both machines
are superseded by the next local join.

## Restructure — family combined, 1886/CICP split (Nov 26, 2026)

Owner feedback on the previous build: after the ITU-R intro (709/2020 up
front), the episode went back and listed the standards one by one — the
ordering felt weird. Fix: ONE combined family explanation across two
segments, and the old combined closer split apart ("Ep8 has both bt1886
and h273 on the same 'slide'. those things are too different to be on
the same page."). New beat map (7 → 6 beats):

1. ITU-R Recommendations (unchanged) · 2. One picture: the triangle
(unchanged narration/clip; side-panel strings sentence-cased) ·
3. Rec.601 and Rec.709 — the package concept first (a standard pins
down primaries + white point AND resolution, frame rates, scanning,
bit depth, transfer/matrix), then 601 (1982: 720×486/576, interlaced,
25/29.97 fps) and 709 (1990s: 1920×1080, 16:9, progressive, 24–60 fps,
sRGB twist) · 4. Rec.2020 and Rec.2100 — 2020 (2012: 4K/8K, progressive
only, 10/12-bit, up to 120 fps, primaries on the spectral locus,
described not numbered) and 2100 (2016: same gamut and frame rates,
brightness redefined — PQ/HLG, HDR), closing on the pattern ·
5. BT.1886 alone (2011: the SDR reference display curve Rec.709 left
unspecified, ~gamma 2.4 with black-level offset, the CRT monitor
response standardized) · 6. H.273 / CICP alone (the labelling
dictionary: code points for primaries/transfer/matrix carried in the
stream/file — H.264/H.265 — so a player knows which standard the
numbers mean).

Narration recorded fresh with Rueful Umbrella for beats 3–6 (raw
54.79 / 46.37 / 31.25 / 35.52 s; ASR-verified word-for-word, no dragged
or false-start takes, no silences ≥1.2 s; a longer first beat-3 take is
kept as beat3-longer-take.bak.mp3). Old beats 3–7 narration and clips
preserved as beatN.pre-restructure.bak.mp3/.mp4 at the episode root;
the combined closer's take is also kept as
beat7-combined-closer.bak.mp3. No gamut coordinates are recited
(standing rule); numeric labels still ride the morphing primaries
on screen (owner kept them), D65 named only.

Visuals: make_clips.py beats 3–6 are now FULL segment-length renders
at 30 fps (render_pipe, frames piped to ffmpeg — never looped). Beats
3–4 share one continuous story: package pills appear, standard cards
slide in on a 1982→2016 timeline, the triangle grows stepwise
601 → 709 → 2020 (beat 4 ends with 2100 holding the triangle while a
brightness gradient fills its card). Beat 5: the 1886 curve traced
against the in=out diagonal with a magnified near-black inset showing
the offset. Beat 6: a video-file card whose three CICP tags land one
by one while the player window's picture corrects itself. All new
on-screen strings are sentence case (Nov 26 standard; canonical
casing kept: sRGB, Rec.709, BT.1886, H.273). Beat 1's diagram script
keeps its document-cover masthead typography (RECOMMENDATIONS etc. —
it depicts a printed ITU cover).

Build note: build_umbrella.py was interrupted twice by VM runtime
restarts and once more mid-portrait; segments were finished with the
build's exact ffmpeg commands one at a time (same filters/durations),
then concatenated exactly as the build does. Resulting plains:
281.19 s landscape / 281.29 s portrait (segment durations 65.17 /
33.47 / 59.57 / 50.40 / 33.97 / 38.60); video vs audio Δ ≤0.021 s;
stereo 48 kHz; zero silences ≥1.2 s in either orientation; joins via
join_umbrella.py v4 OK with 7 subtitle tracks embedded. Subtitles:
33 cues × 7 languages (was 39), last cue ends 281.167 s; beats 3–6
subtitle lists rewritten sentence-aligned in all 7 languages.
On-screen spec figures for fact-check: 601 = 720 samples, 486/576
lines, interlaced, 29.97/25 fps, 8-bit; 709 = 1920×1080, 16:9,
progressive, 24/25/30/50/60 fps; 2020 = 3840×2160 + 7680×4320,
progressive only, 10/12-bit, up to 120 fps; 2100 = 2020 gamut + frame
rates, PQ/HLG; 1886 ≈ gamma 2.4 + black offset; CICP example tags
shown: primaries 9 (Rec.2020), transfer 16 (PQ), matrix 9 (BT.2020).
Stale leftovers on disk (inert, NBEATS=6 ignores them): clips/beat7.mp4,
panels/beat7.ass/.png, headers/*beat7*.

## Loudness normalization (Nov 27, 2026)

The follow-up pass owed after the restructure: build_umbrella.py now
carries the same `loudnorm_fc()` helper as the other 15 episodes
(measure → measured loudnorm → residual trim, target −16 LUFS
integrated / TP −1.5 dBTP), and the narration chain routes
`[1:a]atempo → loudnorm_fc` instead of plain atempo. Helper verified
byte-identical to ep13's implementation; py_compile OK. Plains
rebuilt on the VM (segments rebuilt one run at a time under the
build's skip logic after two timeout kills; one short pseg1 from an
interrupted run was deleted and rebuilt). Verified per-segment
integrated loudness: −16.00 / −15.98 / −16.01 / −16.00 / −16.00 /
−16.00 LUFS (all within ±0.02 LU of target; true peaks ≈ −3.4 dBTP);
both plains −15.96 LUFS, stereo 48 kHz. Durations unchanged:
281.19 s landscape; portrait 281.25 s (one frame from the
restructure's 281.29 — concat rounding on the rebuilt pseg1).
Patched build_umbrella.py (13,946 B) synced to the Mac byte-verified.

## Capitalization pass — Ep8 follow-up (Nov 27, 2026)

Ep8 was excluded from the Nov 26 series sweep (mid-restructure); this
pass closes it. Audited every drawn string in panels.py, make_clips.py,
make_beat1_diagram.py and build_umbrella.py against visual standard 11
(sentence case; canonical casing sRGB / Rec.709 / BT.1886 / H.273 / D65
preserved; mid-string after colon/em dash lowercase; intentional
all-caps labels left alone). The restructure had already sentence-cased
beats 3–6 and beat 2's side panel, and panels.TITLES were clean.
3 strings fixed at source:

- make_beat1_diagram.py: "the United Nations agency for communication
  technology" → "The United Nations agency for communication technology"
- make_beat1_diagram.py: closing caption "not loose suggestions — they
  pin down the numbers everyone must agree on" → "Not loose suggestions
  — they pin down the numbers everyone must agree on"
- make_clips.py (the unused legacy b1() function — production beat 1
  comes from make_beat1_diagram.py): "same numbers everywhere → it
  plays everywhere" → "Same numbers everywhere → it plays everywhere"

NOT touched, per the open ruling with the owner: beat 1's document-cover
masthead in make_beat1_diagram.py — "RECOMMENDATIONS" and
"RADIOCOMMUNICATION SECTOR" (they depict a printed ITU cover). Also
left alone as intentional all-caps / gloss typography: the doc cards'
"RECOMMENDATION" label, the "RECOMMENDATION SERIES" shelf heading, the
series-chip glosses (sound / television / mobile / propagation /
satellite / spectrum), the doc-card glosses ("high-definition
television", "ultra high definition · wide gamut"), the colon-heading
continuation "formal documents — each one a series + a number", and
panels.py's legacy "COLOR SCIENCE FOR COMPUTER GRAPHICS" still title —
the same continuation/gloss treatment the series sweep used elsewhere.
Narration/TTS strings, DISPLAY .replace() patterns and anchor keys
untouched. English SRTs verified clean (33 cues, zero lowercase-start
cues); no subtitle regeneration needed.

clips/beat1.mp4 re-rendered at 30 fps from the fixed source
(verify/cap-b1-phasea.png, verify/cap-b1-closing.png). Note the new
clip is 65.67 s vs the old render's 66.30 s: the old render had been
made against the untrimmed beat-1 take; the new one matches the
production narration (65.16 s segment + 0.5 s tail). Both exceed the
65.17 s segment window, so segments/plains are unaffected — plains NOT
rebuilt, durations unchanged (281.19 s landscape / 281.25 s portrait).
Pickup note for the local build: build_umbrella.py skips segments
whose duration already matches, so delete out/seg/seg1.mp4 and
out/pseg/pseg1.mp4 before the next local build_all or the old seg1
pixels (lowercase caption) will be reused.

- **Format package applied (Nov 28, 2026):** (1) Caption position — `panels.py` CAP_MARGIN_V and the Cap style MarginV in HDR both 54 → 330 (social safe zone, same as Ep1/Ep2). This episode's build regenerates `panels/*.ass` via `panels.write_ass()` inside build_umbrella.py, so no pre-generated .ass sync is needed. Verified with a beat-1 portrait test render through the real build chain: regenerated .ass carries MarginV 330, CapBox bottom edge y=975 of 1280 (305 px above the frame bottom, clear of the bottom-300px UI zone); grabs in `verify-cappos/`. (2) Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared sting layout): settled-frame title block bottom edge y=886 of 1280 (standard: at or above y=920); grab in `verify-introcard/settled-7s.png`. Landscape card byte-identical, unchanged. Mac build: this episode's build SKIPS duration-matching seg/pseg cache, so the cache-clear is mandatory: `rm -f episodes/ep8-bt-standards/out/seg/*.mp4 episodes/ep8-bt-standards/out/pseg/*.mp4` before build_all.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 474-541, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 242.6° (accent lands at ~269.6° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (242.6°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — series reorder: this episode is now Episode 12 (was 8)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 72.6°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 12" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 3, 2026 — owner review fixes: new beat-1 opening, ASR subtitle timing, beat 6 moved out to Ep27

Three owner review items applied in one rebuild:

1. **Beat 1 opening rewritten (owner: the episode must START by naming the
standards the viewer has heard of).** The old opening ("These standards have
an author, and it helps to meet it first.") is gone. Beat 1 now opens:
"You've probably heard these names: Rec. seven oh nine, Rec. twenty twenty,
S T twenty eighty-four. But what are they? Documents — and the two
recommendations share an author, the I T U: ..." then flows into the
existing ITU / ITU-R / BT-series substance unchanged. ("The two
recommendations" because ST 2084 is SMPTE's standard, not an ITU document —
it is named up front as a familiar name only, never attributed to the ITU.)
Beat 1 re-recorded with Rueful Umbrella; old take preserved as
audio-umbrella/beat1-pre-naming-fix.bak.mp3. New take: 67.60 s raw →
73.48 s fitted (was 65.17 s). Beat 1 is now 161 words / 9 sentences.
make_beat1_diagram.py phase constants re-anchored to the new take's ASR
onsets; clips/beat1.mp4 re-rendered (74.00 s).

2. **Subtitle timing ported to the ASR pipeline (owner: subtitles off
timing).** The episode was on the old word-share timing. Audit before the
fix (shipped EN SRT sentence onsets vs ASR-measured onsets): worst offset
−5.56 s (beat 1), with −4.94 s, +4.80 s and +3.26 s elsewhere. New
make_timings.py (modelled on ep8-srgb-texture's) → timings.json; panels.py
write_ass and make_subtitles.py now place every cue from measured word
onsets for all beats and all 7 language tracks. After the rebuild, all 29
sentence onsets land within 0.01 s of the ASR measurements.

3. **Beat 6 (H.273 / CICP) moved OUT — the episode is now 5 beats, ending
on BT.1886.** The beat's script text, panels and all six translations are
preserved in held-beat6-h273.md in this folder; its narration take is kept
as audio-umbrella/beat6-held-h273.bak.mp3 (clips/beat6.mp4 left in place,
unreferenced). The material becomes Episode 27 (working slug
ep27-h273-cicp, end of series; number/slug reserved in build_all.py,
clean_all.py, make_intro_cards.py, gen_dashboard.py and
series-episode-map.md — no folder, no production yet).

New durations: segments [73.48, 33.47, 59.57, 50.40, 33.97] = 250.88 s
plain; finals 267.93 s landscape / 267.97 s portrait with intro+outro
(was 298.23 / 298.30 s). Verified on the VM: 7 subtitle tracks in every
final, loudness −15.94 LUFS (landscape) / −15.95 LUFS (portrait), no
bare-silence pads at the beat joins (longest exact-zero run ≤ 0.048 s),
portrait frame grabs confirm the new opening caption ("You've probably
heard these names: Rec.709, Rec.2020, ST 2084.") and the BT.1886 ending.
chapters.md created (the episode had none): beats at 0:10 / 1:23 / 1:57 /
2:57 / 3:47.

Pickup note for the local build: this episode's build SKIPS
duration-matching segments, and every segment's captions changed — clear
the caches before the next local build_all:
`rm -rf episodes/ep10-bt-standards/out/seg episodes/ep10-bt-standards/out/pseg`
(or run clean_all.py for this episode). The Mac copy of the old beat-6
take was renamed to beat6-held-h273.bak.mp3 to match.

## Dec 5, 2026 — intro-card title proportion fix + on-screen standard-name chips; YouTube publication (with swap)

Two owner-review fixes applied in one rebuild, then publication:

1. **Intro-card title proportion (generator fix).** On the first upload
the episode title rendered noticeably smaller than the "Color Hues And
Other Sorcery" acrostic — title:acrostic cap-height ratio 0.645 against
Ep8's approved 1.375. Root cause: the legacy `fit_wrap` in
build-tools/make_intro_cards.py forced the title into ≤2 lines inside
the 488 px column, so any title with a long word collapsed to the
high-20s px. New `fit_title()` policy: titles already at/above parity
with the acrostic keep the legacy pick exactly (Ep8's card is
byte-identical under the new generator; 49 of 54 overlays series-wide
are unchanged); below-parity titles reflow to 3 lines and size back up
under a ceiling set just under the acrostic's glyph top. Ep10:
landscape title font 28 → 46 px, ratio 0.645 → 1.097; portrait 34 → 46
px, ratio → 1.214. Cards regenerated (intro-card.mp4 /
intro-card-portrait.mp4) and the YouTube thumbnail asset re-extracted
from the fixed card. (The same rescue lifts Ep16 and Ep4 on any future
card regeneration; their current cards were not regenerated.)

2. **On-screen standard-name chips.** All 22 narration mentions of
named standards were audited against timings.json ASR onsets with
frame checks: 17 were already legibly on screen in time; 5 were not
and got chips in the episode's card language (dark rounded chip,
designation in bold white, muted caption under it, outline in the
standard's own card colour; fade + 10 px rise-in over 0.35 s at the
ASR onset): beat 1's opening trio — "Rec.709 / high-definition
television", "Rec.2020 / ultra high definition · wide gamut",
"ST 2084 / the PQ transfer function" (ST 2084 had never appeared
anywhere in the episode) — in make_beat1_diagram.py; "Rec.2100 / HDR
television" in beat 4 (make_clips.py b4n — its card lagged the
mention by ~8.2 s; the chip holds the empty card slot and hands off
as the real card slides in); "Rec.709 / the HDTV standard" in beat 5
(make_clips.py b5n). Clips beat1/beat4/beat5 re-rendered at 30 fps,
durations unchanged; frame pixel-diffs vs the pre-fix finals are
confined to the chip windows (previously covered frames pixel-identical
or encode noise). Chips verified legible in the portrait (blurred-pad)
final at phone scale.

3. **make_clips.py beat-6 existence guard (enabling fix).**
make_clips.py could no longer run at all: its module-level beat-6
block probes `audio-umbrella/beat6.mp3`, which was renamed when beat 6
moved out on Dec 3. A small existence guard now wraps the beat-6
duration/render probe — beat 6's code and held take untouched — which
is what let beats 4–5 re-render.

Rebuilds: VM clean rebuild (clean_all + build_all) SUMMARY OK, built
on top of the card fix's state so the new cards are in the finals;
owner Mac clean rebuild verified from build-log.txt (SUMMARY OK, 73 s;
finals 267.93 s landscape / 267.97 s portrait, 7 subtitle streams
each; subtitle cue counts unchanged: en 67 · fr 62 · es 57 · it 59 ·
pt 56 · zh 47 · pa 52).

Publication: the first upload (https://youtu.be/DdlrbbwvyFU) was
flipped Public on Dec 5, 2026 and added to the playlist, with Ep9's
description Next line added, before the owner's catches stopped the
sequence (Ep9's end-screen re-point and the CC-menu check were still
open at the stop). The corrected cut was staged Unlisted as
https://youtu.be/yDMaPeUc9-k and swapped in on the owner's go:
Public, playlist append-at-END, public order verified Ep1 → Ep10
with the new Ep10 last; Ep9's description Next line corrected to the
new URL and Ep9's end screen re-pointed to it (both click-verified on
the public pages); all 7 subtitle tracks present in the CC menu
(Portuguese uploaded as Portuguese (Brazil) — this episode's
Portuguese is a single unsplit track; no pt-PT variant exists).
DdlrbbwvyFU was then deleted and its "[Deleted video]" playlist
placeholder removed. yDMaPeUc9-k is the current Ep10. Feed launch
stays Wed Dec 23, 2026.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 21 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Also fixed: the legacy panel-still label “Episode 14 · BT Standards” → “Episode 10 · BT Standards” (wrong episode number). Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
