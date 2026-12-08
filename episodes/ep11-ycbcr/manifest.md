# Episode 11 — What is Y′CbCr? — Manifest

## RESTRUCTURE — Dec 4, 2026 (owner decision, later pass)
The weighted-sum beat (the combined episode's beat 2, this folder's
beat 3 since the split) LEFT this episode: the owner ruled it
duplicates the Y row of Episode 12's conversion matrix, so its
"why the weights" folded into Episode 12's matrix-beat opening
instead of moving as a standalone beat. Its take and clips are
preserved here, not deleted: audio-umbrella/beat3-weighted-sum.bak.mp3,
clips/beat3-weighted-sum.bak.mp4, clips/portrait/beat3-weighted-sum.bak.mp4.
Beat 3 is now the NEW closing beat, "The remap is the saving"
(approved scope, Dec 4, 2026): in sRGB the three channels repeat the
same brightness (the redundancy); the remap concentrates brightness
into Y′ once at full precision while Cb/Cr carry only the colour
differences, so the losses hide in fine colour detail and saturated
corners; an honest round trip (chroma subsampled 2×2, inverted)
shows the difference only on colour edges; tally 24 → ~12 bits per
pixel. 132 words, Rueful Umbrella, plain "YCbCr" spoken (display
Y′CbCr), no episode numbers — it closes pointing forward ("Next
time, we take the conversion itself apart"). Animation `b_save` in
make_clips.py: four staged pages (channel brightness pictures → the
remap → round trip + amplified difference → bit-budget bars),
~30 fps, word-share sentence onsets; subtitles regenerated in all
7 languages (EN 39 cues). Portrait layout keeps every label below
the persistent header banner and clear of the MarginV 330 caption
zone (fixed after a first build showed the Y′ label behind the
banner; re-rendered and rebuilt, duration unchanged).
Continuity audit: origins beat ends "That is YCbCr." → the remap
beat opens "So why does the remap save anything?" — reads clean;
no other spoken references to the weighted-sum beat as a separate
beat exist in this episode.
VM build verification (Dec 4, 2026): plains 140.63 s (segments
29.70 / 52.50 / 58.43), with-intro-outro finals 157.63 s,
7 subtitle tracks per final. Frame grabs verified: intro card
"What is Y′CbCr?" (prime, hue 295.1°), new-beat stages in both
orientations. The Mac deliverable is the owner's rebuild from the
synced inputs (clean step required — the segment set changed).

## SPLIT — Dec 4, 2026 (owner decision)
This episode is part 1 of the former combined "What is Y'CbCr / YUV?"
episode: the model and where it comes from. Its beats are (1) the
combined episode's beat 1, (2) a NEW origins beat written and
recorded for the split (Rueful Umbrella; the analog-TV roots —
black-and-white compatibility and scarce bandwidth forced the
luminance/chrominance split; PAL's YUV, NTSC's YIQ; digital Y'CbCr
is that split digitised; staged broadcast-diagram animation in
make_clips.py `b_orig`, phased to the sentence onsets; subtitle cues
translated in all 7 of this folder's subtitle languages), and (3)
the combined episode's beat 2. The combined episode's beats 3–6
became Episode 12, "What is Y′CbCr Matrix?" (ep12-ycbcr-matrix);
their pre-split takes/clips are preserved here as
beat{3,4,5,6}-pre-split.bak.* and the combined finals in
out/stale-pre-split-2026-12-04/.

VM build verification (Dec 4, 2026): plains 127.67 s (segments
29.70 / 52.50 / 45.47), with-intro-outro finals 144.70 s, 7 subtitle
tracks per final, −16.02 LUFS (landscape plain). Joins verified by
lag-aligned cross-correlation (global lag 1216 samples = AAC
priming, corr 0.9999; join 1 corr 1.0000, join 2 corr 0.9999).
Intro cards regenerated with the new title (hue unchanged 295.1°),
settled frame checked in the final. The Mac deliverable is the
owner's rebuild from the synced inputs. Everything below this
section is the combined episode's pre-split manifest, kept as
history.

## Inputs
- `source.md` — verbatim text of the Google Doc's "Y'CbCr" tab (retrieved Nov 25, 2026), plus its linked Wikipedia articles (YCbCr, Chroma subsampling, Luma).
- `script.md` — narration, ~470 words, 6 beats; paraphrased from source, never read verbatim. Voice: Helio (avocado_v2:MAI_03), TTS beats in `audio/beat1–6.mp3`, assembled at atempo 0.92.
- Shared series assets from `../../episode/`: series-intro-sting(.mp4 / -portrait.mp4), series-outro-sting(.mp4 / -portrait.mp4) — 48 kHz versions already present there, used via stream-copy concat. Cover art: `../../cover-page-image.png` (title cards).

## Clip methods
All visuals are programmatic (PIL, 15 fps, 10 s per beat, rendered natively at 1280×720 and 720×1280 by `make_clips.py` → `clips/beatN.mp4`, `clips/portrait/beatN.mp4`). The diagram itself animates — no Ken Burns, no stills drift:
- Beat 1: synthetic scene image splits into Y′ / Cb / Cr planes.
- Beat 2: luma weighted-sum builds up term by term (0.299 / 0.587 / 0.114).
- Beat 3: BT.601 3×3 matrix fills cell by cell and computes a sample pixel (R′0.80, G′0.50, B′0.20) live.
- Beat 4: 0–255 ruler with the limited-range bands highlighted (luma 16–235, chroma 16–240), full vs limited compared.
- Beat 5: sample grid thins 4:4:4 (32 chroma samples) → 4:2:2 (16) → 4:2:0 (8) while luma dots stay at every pixel.
- Beat 6: packed vs planar storage blocks; YUV420 planar layout; FourCC note.

`build.py` assembles per-beat segments (clip looped to narration length, narration atempo 0.92, stereo 48 kHz AAC), overlays a programmatic topic header for the first ~2.9 s of each beat (inside the beat's duration, both orientations), burns word-share-timed captions into portrait (`panels.py` → `panels/beatN.ass`), concats the plain episodes, generates 2.5 s title cards, and builds the with-intro / with-intro-outro variants (sting + title + episode [+ outro], stream-copy concat).

Portrait format (owner correction): no persistent panel — the beat's portrait-native visual fills the full 720×1280 frame; header appears briefly at the beat start only.

## Build history
- Previous worker died on an infrastructure fault during the portrait segment build (Nov 26 ~03:04): landscape plain was done; `out/pseg/pseg5.mp4` was a 48-byte stub, pseg6 missing.
- Completion worker (Nov 26) reused all sound assets (audio, clips, headers, landscape segments, plain landscape) and ran `resume_build.py` — the remaining steps of build.py verbatim (pseg5, pseg6, portrait concat, title cards, 4 sting variants). No finished work was redone.

## Outputs (out/)
| File | Duration |
|---|---|
| ep14-ycbcr-episode-landscape.mp4 | 197.02 s |
| ep14-ycbcr-episode-landscape-with-intro.mp4 | 205.56 s |
| ep14-ycbcr-episode-landscape-with-intro-outro.mp4 | 211.56 s |
| ep14-ycbcr-episode-portrait-native.mp4 | 197.02 s |
| ep14-ycbcr-episode-portrait-native-with-intro.mp4 | 205.56 s |
| ep14-ycbcr-episode-portrait-native-with-intro-outro.mp4 | 211.56 s |

Segment durations (beats 1–6): 26.80 / 37.57 / 35.53 / 33.87 / 31.27 / 31.97 s.

## Verification (Nov 26, completion worker)
- ffprobe on all 6 outputs: audio channels == 2 everywhere; video vs audio stream durations agree within 0.03 s on every file.
- volumedetect, 20 s windows, landscape with-intro-outro: no silent windows. Sting window (0–20 s) −19.8 dB mean; narration windows −29.5 … −32.6 dB mean (≈ −31 dB); final window (outro) −19.1 dB.
- Frame grabs viewed: landscape beat 1 (header + RGB scene), landscape beat 3 (matrix mid-animation), landscape beat 5 at 1 s vs 6 s (4:4:4 → 4:2:2), portrait beats 1, 4, 5; final portrait file at beat-5 t=136 s vs t=141 s (4:4:4/32 samples → 4:2:0/8 samples) — animation confirmed in the shipped files, headers present in both orientations, portrait has no persistent panel.

## Subtitles
- Translations were already embedded in `make_subtitles.py` (sentence-aligned 1:1 with `panels.DISPLAY`); the completion worker ran it to produce `script.fr.md`, `script.es.md`, `script.it.md`, `script.pt.md`, `script.zh.md`, `script.pa.md` (each headed "Machine draft — native review recommended before publishing.", terms per `files/i18n/glossary.md`) and `subtitles/ep14-ycbcr.<lang>.srt` for en/fr/es/it/pt/zh/pa.
- Timing: word-share within beats (character count for zh), offsets from final segment durations, timed to the plain episode.
- Stats: **38 cues in every language** (identical counts, asserted by the script); last cue ends at 197.0 s vs episode duration 197.02 s (within 0.5 s) in all 7 files.

## SOURCE-QUALITY note
Two sections of the Doc's "Y'CbCr" tab are author instruction notes with no body text: "Conversion sRGB to Y'CbCr" ("Spend a good amount of time explaining how the Y'CbCr matrix coefficients are derived…") and "Range Full vs TV" ("Explain the difference between the 2."). Beats 3 and 4 are therefore grounded in the tab's linked Wikipedia articles (YCbCr and its Conversions section) rather than in author research — BT.601 coefficients (Kr 0.299, Kg 0.587, Kb 0.114), the difference-signal rows, and the limited-range values (luma 16–235, chroma 16–240) all come from there. Also: one source sentence is truncated in the Doc itself — "It uses less bits than a full RGB and can pretty much reproduce" ends mid-thought; the narration does not build on the missing ending.

## Known issues (cosmetic, flagged not redesigned)
- Beat 3 matrix scene: the G′ and B′ labels sit on the boundary between the input-vector boxes rather than cleanly above their own box (R′ is fine). Readable, slightly untidy.
- Beat 4 range ruler: the adjacent "235" and "240" tick labels at the right edge of the ruler crowd/overlap slightly ("23540" jumble at small size). Values are also stated in the header line and narration.
- Portrait visuals are vertically centred with dark space above/below in some beats (native portrait layouts from `make_clips.py`); no panel, per the owner's format rule.

## Mac sync
DONE Nov 26, 2026 (completion worker): the Mac was reachable after all. Synced to `/Users/fcoulombe/src/ColorScienceBook/episodes/ep14-ycbcr/`: all 6 renders in `out/` (byte counts verified identical to the VM files), 7 SRTs in `subtitles/`, script.md, source.md, script.fr/es/it/pt/zh/pa.md, manifest.md, build.py, resume_build.py, make_clips.py, make_subtitles.py, panels.py, title-landscape.mp4, title-portrait.mp4. Intermediates not synced (audio/, clips/, frames_anim/, headers/, panels/, out/seg/, out/pseg/, title_frames_*/) — regenerable from the synced scripts plus the TTS pipeline.

## Narration fix — narrator says "YCbCr", not "Y prime CbCr" (Nov 26, 2026)
Owner direction: "the narrator should say ycbcr and not y prime cbcr. it sounds weird." Spoken text changed in `script.md` + `panels.py` NARR (identically); written Y′CbCr typography in captions/subtitles unchanged:
- Beat 1: "Y prime C b C r is a family…" → "Y C b C r is a family…"
- Beat 2, first four sentences replaced: "That brightness channel is called luma, and the prime matters. The Y in Y C b C r is a primed Y, and a primed Y is not plain Y. Plain Y is luminance, a linear measure of light. The primed Y is gamma-encoded brightness, computed from gamma-corrected R G B." (rest of beat 2 unchanged)
- Beat 3: "…out come Y prime, C b, and C r." → "…out come Y, C b, and C r."
- Beat 6: "Digital Y prime C b C r gets called Y U V anyway…" → "Digital Y C b C r gets called Y U V anyway…"
- script.md's TTS-spelling note example updated to "Y C b C r".
- `panels.py` DISPLAY chain updated to match: "Y C b C r" → "Y′CbCr", "primed Y" → "Y′". Verified output — beat 2 captions read "The Y in Y′CbCr is a Y′, and a Y′ is not plain Y. … The Y′ is gamma-encoded brightness…"; frame grab of portrait beat 2 confirms the burned caption renders "Y′CbCr" / "Y′" correctly.
- Series sweep: no other episode's `script.md`/`panels.py` contains the spoken form "Y prime C b C r" (or any standalone spoken "Y prime") — ep14 was the only one. (The French subtitle text in `make_subtitles.py` still phrases beat 2 as "Y prime…" — written translation text, left untouched per the fix scope; timings only were regenerated.)

Re-recorded with Rueful Umbrella (avocado_v2:vd2_somber_umbrella); replaced takes preserved at the episode root as `beatN-yprime.bak.mp3`:
- Beat 1: 28.27 s → 27.36 s (169 wpm, clean single take)
- Beat 2: 37.61 s → 41.18 s — the full take DRAGGED again (115.6 s, ~56 wpm, 5.6 s silence); re-recorded in sentence groups (6 takes, incl. splitting the "Plain Y…" / "The primed Y…" pair after their combined take dragged at 53.4 s), trimmed and concatenated at 64 kbps to match siblings: 156 wpm, no silences ≥1.2 s.
- Beat 3: 37.56 s → 36.72 s (155 wpm, clean)
- Beat 6: 33.53 s → 34.75 s (147 wpm, clean)
- Raw narration delta +3.04 s → episode delta ≈ +3.3 s at segment level.

Rebuild (VM): `build_umbrella.py` plains rebuilt — landscape 221.63 s, portrait 221.65 s (the prior on-disk plains, 197.02 s, were the Helio build; this is the first full Umbrella plain build of ep14). Segment durations (beats 1–6): 29.74 / 44.76 / 39.91 / 34.88 / 34.57 / 37.77 s. `make_subtitles.py` re-run: 38 cues × 7 languages, timings regenerated. Verification: video vs audio stream durations agree within 0.015 s on both plains; stereo 48 kHz throughout; zero silent windows ≥1.2 s in either plain cut; English SRT and `panels/beat2.ass` render "Y′CbCr"/"Y′". Build note: the first build run was killed by a daemon restart mid-portrait-stage and two ffmpeg encodes were OOM-killed by concurrent episode builds; the portrait stage was completed with a resume runner executing build_umbrella.py's own portrait block verbatim (single-threaded ffmpeg as a memory guard on the later segments). Joined variants (with-intro / with-intro-outro) regenerate on the next local `build_all.py` run.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 8 on-screen strings (make_clips.py); clips re-rendered. Sources fixed only; plain cuts/joins rebuild via the local build_all.

## Nov 26, 2026 (late) — MPEG/JPEG pronunciation + ranges diagram + beats 1/6 visuals

Three user flags, one rebuild:

1. **Pronunciation (user correction):** beat 1's narration spelled "J P E G, M P E G" letter by letter; both are pronounced as words. Spoken text in script.md + panels.py NARR now reads "...in jay-peg, em-peg, D V B, and Blu-ray." (DVB stays letter-spelled). DISPLAY chain maps jay-peg→JPEG, em-peg→MPEG, so captions/subtitles keep the canonical written forms (verified in panels/beat1.ass and the English SRT). Beat 1 re-recorded with Rueful Umbrella: 27.312 s raw (old 27.360 s — the voice paces the word forms at nearly the same length; segment 29.687 s vs 29.739 s). ASR transcript confirms "in JPEG, MPEG, DVB, and Blu-ray" — JPEG/MPEG as single words, DVB as letters; no dragged take, no false start, longest silence 0.86 s. Old take preserved as `beat1-letterpeg.bak.mp3`. Standing rule added to files/Context.md: acronyms pronounced as words are written as words in spoken text (MPEG = "em-peg", JPEG = "jay-peg"); letter-pronounced acronyms stay spaced.
2. **Ranges diagram (beat 4, user screenshot):** the axis numbers overlapped — every ruler drew all five ticks (0/16/235/240/255), so 235 and 240 sat on top of each other, and the footroom/headroom line collided with the luma tick labels. Fixed at the source in make_clips.py b4: each ruler now carries only its own ticks (luma 0/16/235/255, chroma 0/16/240/255, full 0/255), and the layout was re-spaced so the footroom/headroom line sits in its own clear band. Frame-verified in both orientations, zero overlaps. Old clips backed up as `beat4-overlap.bak.mp4` / `beat4-overlap-portrait.bak.mp4`.
3. **Beat 6 packed/planar (user: the pop-in "means nothing"):** new animation in make_clips.py b6 tells the memory-order story — six real pixels sampled along the toucan photo's bill appear in read order; their samples stream out (flying cells, sweep highlight on the source pixel) into the packed interleaved row (Y′ Cb Y′ Cr …); the same samples then fly apart and regroup into the planar arrays (12 Y′ / 6 Cb / 6 Cr; the planes' remaining cells fade in dim and a brightening wave completes the frame at ~8.5 s). Packed cells dim once their sample has moved. Frame-verified early/mid/final in both orientations. Old clips: `beat6-popin.bak.mp4` / `beat6-popin-portrait.bak.mp4`.
4. **Beat 1 prism decomposition (user inspiration: Wikipedia YCbCr.GIF):** the flat synthetic-scene plane spread is replaced by a REAL photo separating into its true BT.601 planes. Photo: "Keel-billed toucan in Costa Rica 01", Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Keel-billed_toucan_in_Costa_Rica_01.jpg), stored locally at `assets/toucan-photo.jpg` for reproducibility. Y′ is the photo's true luma (grayscale); Cb/Cr are its true decompositions visualised on the blue–yellow / red–cyan axes (Wikipedia convention). Landscape: the stack fans sideways (each plane ~75% exposed); portrait: vertical stack; label chips sit in each plane's bottom-right corner (the corner no neighbour covers). Mid-animation frames show one solid mid-split. Old clips: `beat1-flatplanes.bak.mp4` / `beat1-flatplanes-portrait.bak.mp4`.

Rebuild (VM): make_clips.py now renders at 30 fps (FPS 15→30, all beats; beats 1/4/6 re-rendered now, 10.000 s each, both orientations). Segments 1/4/6 rebuilt one at a time with build_umbrella.py's exact commands, ffmpeg single-threaded as a memory guard (two OOM kills + runtime restarts hit the unguarded attempts). Plains: **221.595 s landscape / 221.612 s portrait** (was 221.63/221.65; delta = the beat-1 narration change only — visual beats kept their segment durations). Subtitles regenerated: 38 cues × 7 languages. Joins re-run (join_umbrella.py): all four variants OK, 7 subtitle tracks embedded in each, video/audio durations agree within 0.04 s. Zero silent windows ≥1.2 s in either plain. Frame grabs from the JOINED files verified: ranges diagram clean at beat 4, prism stack + burned caption clean at beat 1 (portrait). One transient: during beat 6's streaming phase, a flying cell briefly crosses the "Packed —" label (~0.3 s per flight); all at-rest states have zero text overlap.

## Nov 27, 2026 — Progressive reveal removed from beats 2–5 (visual standard 12)

Owner approved applying the Ep16 treatment series-wide (Nov 27, 2026): information pages appear whole from frame 1; a highlight may follow the narration, but content is never withheld. Audit of every timed gate in make_clips.py (~19 flagged hits) and the outcome, per beat:

| Beat | Timed-reveal elements found | Class | Outcome |
|---|---|---|---|
| 1 — prism decomposition | Plane stack separates 1.6–5.2 s; plane labels gated at u>0.55 (they would be covered by the overlapping planes earlier); "JPEG · MPEG · DVB · Blu-ray" chip at t>5.5 | (b) genuine demonstration — the split IS the explanation; end state holds the full page | KEPT unchanged (the form approved Nov 27) |
| 2 — luma sum | R′/G′/B′ bars grow staggered over 0.5–3.9 s; Y′ result row withheld until 3.6 s and its value counts up to 5.4 s; Y vs Y′ notes at 5.6 s; Cb/Cr line at 7.6 s | (a) withheld content | FIXED: bars at final length, Y′ row at its final 0.555, both notes and the Cb/Cr line all present from frame 1; highlight ring follows the narration on the old schedule (inputs 0–3.6 → Y′ row 3.6–5.6 → notes 5.6–7.6 → Cb/Cr line 7.6–10) |
| 3 — matrix | Nine coefficient cells appear one by one (1.0–5.95 s); output vector withheld until 6.0 s with values counting up; closing lines at 7.8 s | (a) withheld content | FIXED: all nine cells, the output vector at final values (0.56 / −0.20 / +0.17) and the closing lines present from frame 1; ring: input+matrix 0–6.0 → output 6.0–7.8 → closing lines 7.8–10. The matrix ring's bottom hugs the cells exactly (landscape matrix bottom sits at the closing lines' y, so any padding would strike through that text) |
| 4 — ranges | Luma highlight box shrinks 0–255 → 16–235 over 1–3 s; footroom line + chroma ruler withheld until 3.4 s; full ruler until 6.4 s; closing warning until 8.4 s | (a) withheld content | FIXED: all three rulers, the footroom line and the warning present from frame 1; luma box frozen at its final 16–235 (the side-by-side rulers are the comparison); ruler() itself untouched, so the Nov 26 per-row tick fix is intact; ring: luma 0–3.4 → footroom+chroma 3.4–6.4 → full 6.4–8.4 → warning 8.4–10 |
| 5 — subsampling | One grid cycles 4:4:4 → 4:2:2 → 4:2:0 at 3.3/6.6 s — each mode replaces the previous one, so the comparison can never be read | (a) withheld content | FIXED (redrawn): all three modes on screen together as three panels (landscape side by side, portrait stacked), each with its label and chroma-sample count, shared legend below; same cell/dot rendering, smaller; ring follows the narration's mode order on the old switch schedule (0–3.3 / 3.3–6.6 / 6.6–10) |
| 6 — memory order | Samples stream in read order into the packed row, then regroup into the planes; labels and closing lines arrive with the stages they name | (b) genuine demonstration — the motion is the explanation; end state holds the full page | KEPT unchanged (the form approved Nov 27) |

- Clips re-rendered at 30 fps (10.000 s each, both orientations) for beats 2–5 only; beats 1/6 clips untouched. Pre-fix clips preserved at the episode root as `beatN-reveal.bak.mp4` / `beatN-reveal-portrait.bak.mp4`.
- Plains rebuilt with build_umbrella.py in one monolithic run (exit 0, no OOM): video streams 221.591 s in both orientations; format duration 221.620 s (audio stream 221.620 s — AAC padding in the build's loudnorm chain; per-segment deltas vs the previous build ≤11 ms on beats 3/4/6; narration, script and subtitles unchanged; A/V agreement 0.029 s, inside the 0.04 s tolerance used in earlier verifications).
- Verification: start/mid/end frame grabs of beats 2–5 taken from BOTH built plains (24 frames in verify_frames/reveal-fix/; clip-level previews in verify_frames/reveal-fix-preview/) — every fixed page is complete from its first frame, rings land on the correct elements in every window, beat 4's tick labels remain clean in both orientations.
- Observed, pre-existing, left as-is: in portrait, beat 4's closing warning (at 0.93H) sits in the burned-caption band, so two-line captions intermittently cover its centre — the line's position is unchanged from the previous build; and the build's topic header briefly overlays ring tops at segment starts, as elsewhere in the series.
- Joined variants (with-intro / with-intro-outro) in out/ still contain the previous plains; they regenerate on the next local build_all.py run.

## 2026-11-28 — format package rollout (caption position + intro card)
- Caption position: panels.py CAP_MARGIN_V and the .ass Cap style MarginV 54 → 330 (social safe zone, Ep1/Ep2 standard); panels/*.ass regenerated with write_ass — caption box bottom now y=975 (305 px above the frame bottom, clears the bottom-300px Reels/TikTok/Shorts UI zone). Verified by a beat-1 portrait test render through the build's own chain (verify-cappos/). Splitting algorithm, font and box style untouched.
- Portrait intro card regenerated with the fixed make_intro_cards.py (title block ends at or above y=920; measured on the settled 7 s frame, see verify-introcard/). Landscape card byte-identical, unchanged.
- Mac rebuild needs the seg/pseg cache-clear first (see build notes); the intro card needs no clear (feeds only the join).

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-592, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 347.6° (accent lands at ~18.2° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (347.6°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

## Nov 28, 2026 — beat-join tail fix (series audit)
Series beat-join audit (build-tools/beat-join-audit.md) found three tight joins, including the hardest truncation in the series: beat 2 → 3 had a 0.00 s tail with narration energy at −36 dB RMS in the final 50 ms (a syllable audibly clipped), air 0.12 s; beat 4 → 5 air 0.34 s; beat 5 → 6 air 0.34 s. Fix at the source: TAIL_PAD {2: 0.700, 4: 0.466, 5: 0.361} in build_umbrella.py (apad in the audio chain, loop_fc fills the visual). Verified on a VM test build: tails 0.00 → 0.67 s, 0.23 → 0.70 s, 0.34 → 0.70 s; join air 0.12 → 0.79 s, 0.34 → 0.80 s, 0.34 → 0.70 s; unpadded segment durations bit-identical. Subtitles probe the built segments for offsets. Owner rebuild: clean_all + build_all ep14-ycbcr.

## Nov 28, 2026 — ring() retired across the episode; beat 2 becomes an animated derivation; beat 6 cut to a still

Owner, from a screenshot of beat 2: the white highlight rectangle "moves around but doesn't follow the sound" — directed: get rid of it or generate a nicer sequence showing where the numbers come from and how they're used to calculate luma and chroma. Then, same day: "that problem is all across that episode" — the ring dies in every beat. And for beat 6, from a screenshot of a Cr cell mid-flight over the "Planar" heading: the looping flight animation "is not useful — show the image or dont".

Root cause: beats 2–5 were static pages (standard 12) with ring() jumping on hard-coded schedules inside 10 s clips the build looped against 35–45 s narrations — the ring could never follow the sound, and beat 2's ring order also contradicted its narration. Structural fix: beats 2–5 clips now render at full padded segment length (make_clips.py beat_frames(), mirroring build_umbrella.py TAIL_PAD so loop_fc takes its passthrough path — a clip shorter than the padded segment would crossfade back to its first frame during the join tail; the first VM build attempt also OOM'd on the xfade path and passes cleanly on passthrough). Narration, durations and build behaviour unchanged.

| Beat | Old ring schedule (clip time) | Remedy |
|---|---|---|
| 2 — luma sum | inputs 0–3.6 → Y′ row 3.6–5.6 → notes 5.6–7.6 → Cb/Cr line 7.6–10 (wrong order vs narration) | Full animated derivation, ASR-timed (below) |
| 3 — matrix | inputs+matrix 0–6.0 → outputs 6.0–7.8 → closing 7.8–10 | On-element emphasis: narrated vector/row brightens, matrix row warms; windows from ASR onsets |
| 4 — ranges | luma 0–3.4 → footroom+chroma 3.4–6.4 → full 6.4–8.4 → warning 8.4–10 | Narrated ruler at full brightness + heavier range box, others at 74%; footroom line and warning brighten on their sentences |
| 5 — subsampling | panels 0–3.3 / 3.3–6.6 / 6.6–10 | Spoken panel full, other two dimmed ~50%, during the mode walk only (17.5–30.4 s); all full before/after |
| 6 — plane layout | (no ring; packed→planar cell flights looped) | Cut to the still image: final settled layout from frame 1 — strip, complete packed row, complete Y′/Cb/Cr planes, closing lines. Owner rule: an animation that loops without adding information gets cut to the still image |

Beat 2 derivation stages (ASR word onsets, segment seconds; faster-whisper small.en on the beat-2 take): definitions land at 11.59 ("Plain Y is luminance") and 16.26 ("The primed Y is gamma-encoded"); BT.601 sensitivity caption at 22.04 ("In BT.601, it is a weighted sum" — weights track the eye's brightness sensitivity: green counts most, blue least); each channel's contribution grows under its bar as its coefficient is spoken (0.299 @ 26.35 → 0.80×0.299 = 0.2392; 0.587 @ 29.17 → 0.2935; 0.114 @ 32.39 → 0.0228; labels carry the exact 4-decimal products so they sum to the established Y′ = 0.555); at 34.55 the three contributions slide into the Y′ row, stack in channel colours and crossfade to uniform grey at 0.555; chroma gauges fade in on their sentences (Cb @ 35.52, Cr @ 38.24) — a 0–1 axis with channel and Y′ marked and an arrow spanning the gap, titled "Cb = B′ − Y′" / "Cr = R′ − Y′" (no numeric difference shown: true Cb/Cr carry the 0.564/0.713 scale that belongs to beat 3's matrix); closing line lands at 41.24 ("Green is never stored"). Beats 3–5 emphasis windows likewise sit on ASR onsets (beat 3: 2.98 / 7.37 / 11.33 / 21.65 / 25.78 / 28.67; beat 4: 1.98 / 10.30 / 14.06 / 22.35 / 27.22; beat 5: 17.52 / 21.89 / 26.52 / 30.35).

- ring() is deleted from make_clips.py (zero references); emphasis helpers _hl()/_mix() added. Beat 1 untouched (its motion is the demonstration; it never had a ring). Old clips preserved at the episode root: beat{2,3,4,5}-ring.bak.mp4 / -ring-portrait.bak.mp4, beat6-flight.bak.mp4 / beat6-flight-portrait.bak.mp4.
- Verification (verify-b2sequence/, 48 grabs): beat-2 stages from the regenerated clips AND from the built seg2/pseg2 — contributions land on their spoken coefficients, the stack resolves to a uniform grey 0.555, gauges land on their sentences, and the tail-pad frame (45.0 s) holds the settled page instead of looping back to the empty start. Frames sampled across EVERY beat from the built segments, both orientations — no white ring/rectangle in any. Beat 6 late frames (36 s, both orientations) show the settled layout with nothing overlapping the headings. Portrait chain verified through the real build: persistent "Luma vs luminance" banner and MarginV-330 burned captions intact. Plains rebuilt on the VM: 223.152 s in both orientations (= previous 221.620 + the 1.527 s of TAIL_PAD added by the Nov 28 beat-join fix).
- Observed, pre-existing, left as-is: in portrait the persistent topic banner overlays the top of beat 6's strip heading, and MarginV-330 captions transiently cover low page content (beat 2's Y′ row, beat 6's closing line) while their sentences are spoken — both are the series' standing portrait behaviour, unchanged by this pass.
- Context.md standard 12 now carries the Ep14 amendment (ring retired episode-wide; beat 2 the owner-directed animated-derivation exception; beat 6 under the "show the image or dont" rule). Other episodes still using ring() — ep6, ep9, ep11, ep15, ep16, ep17 — are untouched by this pass.
- Owner rebuild (clean is mandatory — clip durations changed from 10 s loops to full segment length, and cached segments must not be reused): clean_all.py ep14-ycbcr, then build_all.py ep14-ycbcr.

## Nov 28, 2026 — series reorder: this episode is now Episode 8 (was 14)
Owner reorder (Nov 28, 2026): the old episodes 13–16 (SDR, Y'CbCr, DCI-P3, HDR) moved up to positions 7–10; the old 7–12 shifted to 11–16. Folder slug unchanged — the number is presentation, not identity. Card hue follows the NEW number (golden-angle formula in build-tools/make_intro_cards.py): this episode's rotation is now 242.6°. Intro cards (landscape + portrait) and outro cards (landscape + portrait) regenerated on the VM; verified 10.00 s / 6.000 s where sampled, portrait block ends at y=897, and the centre-tile hue lands on the same value the owner-approved golden-angle demo produced for this rotation. The Google Doc's tag for this episode now reads "Episode 8" (renumbered via a collision-safe placeholder pass, verified by re-reading the Doc: numbers 1–17 each used exactly once, no placeholders left). build_all.py, gen_dashboard.py, series-episode-map.md and Context.md encode the new order. Cards feed only the join — no cache-clear needed for the card change itself.

## Dec 1, 2026 — room-tone bed ported from Ep7 (apad dead-air joins fixed)
Port of Ep7's room-tone join fix (owner decision Dec 1, 2026: fix the unreleased apad episodes only; Ep3 shares the defect and stays exactly as published). build_umbrella.py now mixes a room-tone bed under every segment tail -- pink noise, low-passed at 9 kHz, gained to each beat's own fitted floor level, silent until 0.25 s before the fitted take ends, fading in under the decaying tail and continuing at floor level through the whole pad -- so a padded join no longer drops into apad's exact digital zeros while the narration's own pauses sit on a noise floor. The floor is probed through the beat's own fitted chain at the centres of its first substantial pauses (per-frame RMS scan, median of up to three; head probe only as fallback -- these takes fade in over ~20 ms of digital zero and most carry a breath before the first word, and peak-based silencedetect fragments the breathy pauses). Durations, TAIL_PAD values, captions, timings, narration and visuals unchanged. Verified on full VM builds through the production chain (landscape plain; same measurement as Ep7: exact-zero share of each join gap, longest zero run, gap RMS). Owner rebuild: clean_all + build_all (clean mandatory -- segments are cached; this build skips duration-matched segments).
Before (Nov 29 local plain): padded joins beat 2 -> 3: 76.4% exact zeros, longest zero run 0.619 s, gap RMS -60.8 dBFS; beat 4 -> 5: 49.6% zeros, 0.427 s run, -55.9 dBFS; beat 5 -> 6: 37.8% zeros, 0.299 s run, -56.4 dBFS. Unpadded joins were 0% zeros.
After: every join 0.0% zeros, longest run 0.000 s; gap RMS -56.7 dBFS (beat 2 -> 3), -53.3 dBFS (beat 4 -> 5), -55.2 dBFS (beat 5 -> 6), in line with the episode's own pause floor (unpadded joins -53.4...-54.0 dBFS).

Dec 1, 2026 — owner Mac rebuild verified: finals fresh 19:35 EST, 7 subtitle streams in both finals, plain duration 223.152 s (unchanged vs pre-fix baseline); landscape-final join beat 2 -> 3 measured 5.8% exact-zero share (scattered AAC samples, no dead-air stretch), longest zero run 0.012 s (was 0.619 s), gap RMS -55.7 dBFS.

## Owner-review rework (Dec 3, 2026)

Five items from the owner's review of the Mac-built cut; narration unchanged throughout.

- **Beat 3 — derivation animation (new phase 4, from 28.67 s).** The matrix page fades into a derivation page: the Rec. 709 primaries + D65 are plotted and labelled on a filled chromaticity diagram (ghost triangles for 601 and 2020 appear as they are named), the coordinate strings fly off the diagram and land as the Kr/Kg/Kb weight chips (0.2126 / 0.7152 / 0.0722), those weights generate the BT.709 matrix beside a BT.601 mini-matrix (with the 0.5/(1−Kb) and 0.5/(1−Kr) scale captions), and the closer decodes one pixel (0.30, 0.85, 0.25) both ways — 709 round-trips exactly, the 601 decode shifts it to (0.34, 0.95, 0.27), computed with the true matrix inverses. Sub-timings after the last ASR onset are word-share estimates, noted in the code.
- **Beat 5 — live subsampling demonstration (full replacement).** A synthetic test chart (hard colour blocks, red/black text card, 2 px red/teal stripes, diagonal edge) is converted with the episode's own BT.601 matrix; chroma block-averages 1×1 → 2×1 → 2×2 at the ASR onsets (17.52 / 21.89 / 26.52, 0.9 s transitions) while luma is never touched. Views: the reconstruction, a chroma-only view (brightness flattened), and a magnified patch with the sample grid (white luma dot per pixel, orange chroma dots thinning per mode); the notation phase outlines the 4×2 block; the closer pulses the luma edge map over the 4:2:0 reconstruction. J:a:b labels + "N chroma samples per 32 pixels" counts kept, subordinate.
- **Portrait layout audit (all beats).** Collisions found and fixed at the source: beat 1 plane stack (banner over the photo plane, caption over the Cr plane) re-packed to y 182–788; beat 2 Y′ row (was inside the caption box) moved to 736–832 via tighter pitch; beat 4 rulers re-packed (labels 192/452/672, ticks end ~834 — the owner's screenshot); beat 5's new layout is inside the band by design; beat 6 strip + closing lines (owner's screenshot) moved (strip label 181, rows end 808, closing lines below the caption box). Beat 3 verified collision-free. All verified with frame grabs from the built finals, banner + burned captions in place, both orientations.
- **Beat 6 chip colours (owner decision, replacing the same day's legend idea).** Component chips now carry FIXED channel colours — Cb flat blue (90,140,255), Cr flat red (255,70,60), Y′ greys by value — in the packed row and the planes, both orientations. The per-sample false-colour tints (`_cb_vis`/`_cr_vis`) no longer colour any chip; the Y′/Cb/Cr text labels stay. (Beat 1's photo planes are true decompositions, not chips, and are unchanged; beat 2's gauges already used flat channel colours.)
- **Audio: the beat 4→5 "robotic" join — root cause + fix.** Two stacked defects. (1) The VM's segments were built Nov 28, before the Dec 1 room-tone-bed port: their TAIL_PAD tails were bare apad digital zero (seg4 pad −145.9 dBFS, 94.8% exact zeros); the current build_umbrella.py bed chain was verified healthy (bed alone renders at the probed floor) and the rebuilt seg4 pad measures −54.63 dBFS, 0.0% zeros. (2) The plains were assembled by stream-copy concat, which loses each segment's AAC priming/edit-list compensation mid-file: at every beat head the plain carried ~50 ms of priming dead air plus a ~150 ms smeared ramp (old portrait plain, beat 5 head 25 ms windows: −inf, −147, −108, −85, −77, −58, −43, −34 vs seg5's own −89, −81, −64, −53, −38, −21, −7; the owner's Mac final showed the same duck: −99, −98, −83, −66 …). Fix at the source: `assemble_plain()` in build_umbrella.py now assembles both plains by decoding each segment (edit list honoured, priming skipped), concat filter, per-input `aresample=48000:async=1`, one re-encode (video crf 12, the join's normalise-pass setting). After: beat 5's head in both finals is sample-faithful to seg5 (cross-correlation 0.98; aligned profile identical within 1 dB in every 25 ms window), longest exact-zero run within ±1 s of the join is 0 ms, and beat 4's tail sits on the bed at ≈ −55 dBFS through the boundary.

## Outputs after the rework (VM build, Dec 3, 2026)

| File | Duration |
|---|---|
| ep11-ycbcr-episode-landscape.mp4 / -portrait-native.mp4 (plains) | 223.13 s |
| …-with-intro.mp4 (both orientations) | 233.10 s |
| …-with-intro-outro.mp4 (both orientations) | 240.13 s |

Segment durations (beats 1–6): 29.70 / 45.47 / 39.91 / 35.34 / 34.93 / 37.77 s. Every final carries 7 subtitle tracks (en, es, fr, it, pt, zh, pa — no Hindi track, as before). Loudness: −15.86 LUFS integrated, true peak −3.4 dBTP (both orientations).

## Dec 4, 2026 — chroma sample offset added to beat 5 (owner-approved)

The owner flagged that beat 5 covered the subsampling ratios but never said WHERE the kept chroma sample sits, and approved the addition the same day. Beat 5 only; all other beats' narration, takes and timings are untouched.

- **Narration (+57 words, inserted after "…a quarter of the color samples.", closing line kept last):** "But the ratio does not say where the kept sample sits. In video, it sits on the left edge of its block, halfway down. In a jay-peg still, it sits dead center. Half a sample apart. Rebuild the picture with the wrong position, and the color shifts off the edges it belongs to. That is color fringing." Facts as approved: video (MPEG-2 / H.264 default) = horizontally cosited with the left luma column, vertically centred; JPEG/JFIF = dead centre; the two are half a luma sample apart horizontally; a wrong-position rebuild fringes.
- **Take:** beat 5 re-recorded IN FULL with Rueful Umbrella via build-tools/umbrella_record.py — 52.12 s raw, 147 wpm, no silence ≥1.0 s at −45 dB, ASR transcript verified word-for-word. Previous take preserved as `audio-umbrella/beat5-pre-chroma-offset.bak.mp3`; previous clips as `beat5-pre-offset.bak.mp4` / `beat5-pre-offset-portrait.bak.mp4`.
- **Animation (make_clips.py b5, re-timed to the new take's ASR onsets):** mode walk now at 17.76 / 21.26 / 25.37. New offset phase in the side panel: from 29.20 the panel is a siting schematic (one 2×2 block, white luma dot per pixel centre, panel label "Where the kept sample sits"); the kept-sample marker (disc split Cb blue / Cr red, the flat chip colours) lands on the left column at mid-height at 34.17 ("In video…"), a second marker lands dead centre at 38.89 ("In a jay-peg still…", first marker dims), and the half-sample gap is dimensioned at 42.35. From 44.39 the main view rebuilds with the wrong position — the stored 4:2:0 chroma (this episode's own BT.601 matrix) slides half a luma sample sideways over 0.9 s and holds; measured effect is exactly edge-local (stripes region mean |Δ| 37/255, smooth sky 0). At 50.33 the mode line names it ("colour fringing — colour off the edges it belongs to", white); at 52.52 the closer restores the correct reconstruction with the luma-edge pulse, as before. White text only; portrait keeps every element inside the clear band (side panel ends y=808). Pre-fix clips/frames verified at 9 phase times × 2 orientations; final-cut grabs in verify-offset/.
- **Subtitles:** the 6 new sentences added 1:1 to every language list in make_subtitles.py (fr/es/it/pt/zh/pa machine drafts in the file's existing style); English derives from panels.DISPLAY as usual. SRTs regenerated by the episode's word-share method: EN 58 → 65 cues; beats 1–4 cues byte-identical to the previous files (text AND time), beat 6's cues shifted by exactly the beat-5 growth (+22.08 s) and otherwise unchanged. panels/beat5.ass regenerated by the build (same cue texts as the EN SRT).
- **Build (VM, full pipeline):** make_clips (beat 5 only, 1712 frames/orientation) → build_umbrella.py → make_subtitles.py → join_umbrella.py. Segment durations (beats 1–6): 29.70 / 45.47 / 39.91 / 35.34 / **57.01** / 37.77 s — beats 1–4 and 6 identical to the Dec 3 baseline. The stale ep10-/ep14-named outputs of earlier numbering eras were moved to out/stale-pre-offset-2026-12-04/ so the join's exactly-one-plain rule holds; new outputs carry the ep11 slug.

## Outputs after the chroma-offset addition (VM build, Dec 4, 2026)

| File | Duration |
|---|---|
| ep11-ycbcr-episode-landscape.mp4 / -portrait-native.mp4 (plains) | 245.17 s |
| …-with-intro.mp4 (both orientations) | 255.17 s |
| …-with-intro-outro.mp4 (both orientations) | 262.20 s |

Every final carries 7 subtitle tracks (en, es, fr, it, pt, zh, pa — no Hindi track, as before). Loudness: −15.88 LUFS integrated, true peak −3.4 dBTP (both orientations). Join verification (the Dec 3 method): at sample-exact alignment, beat 5's and beat 6's heads in the portrait plain cross-correlate 1.000 with their standalone segments, 25 ms RMS profiles match window-for-window, and the longest exact-zero run within ±1 s of either join is 19 ms (beat 4→5, inside the room-tone bed) / 0 ms (beat 5→6). chapters.md created with the new beat timings (this episode had none).

## Dec 5, 2026 — name-chip audit, format-line loop-timing fix, YouTube live

**Name-chip audit (owner's Dec 5, 2026 standing rule — standard names on screen when mentioned).** Every named-standard mention in the narration was audited against the finals. No BT designation is mentioned anywhere in this episode; the designations named are YCbCr, RGB, JPEG, MPEG, DVB, Blu-ray, PAL, YUV, NTSC, YIQ. All were already covered — the Y′/Cb/Cr component labels, the "PAL — YUV" and "NTSC — YIQ" chips landing on their mentions, the closing "that is Y′CbCr" line — EXCEPT one mistimed graphic in beat 1.

**Root cause.** The designed beat-1 line "JPEG · MPEG · DVB · Blu-ray" was gated `if t > 5.5` inside beat 1's 10 s staged loop clip (`b1()` in make_clips.py). The build joins loop copies with crossfades, giving an effective loop period of ≈9.2 s, so in the loop's second pass the gate hid the line for final-cut ≈19.8–24.9 s — exactly while the narration speaks JPEG (≈23.0 s), MPEG (≈23.4 s) and DVB (≈23.9 s); Blu-ray (≈24.7–25.6 s) caught only the line's return at its tail. No clip-time window can cover the list in the second pass without covering the whole loop.

**Fix (owner-approved).** The `t > 5.5` gate was removed in `b1()` — the formats line is now drawn on every frame, exactly like the "One brightness channel + two colour channels" line directly beneath it (position bottom-left, font and muted colour unchanged; the beat's animation is frame-identical). One honest consequence: the line is now also present during the segment's first ~5.5 s — it no longer makes a staged entrance.

**Rebuilds.** Beat-1 clips re-rendered at 30 fps (both orientations, 10.000 s each); clean rebuild on the VM verified — finals unchanged at 157.63 s landscape / 157.63 s portrait, 7 subtitle streams each; frames at final-cut 20.5 / 22 / 23 / 24 / 25 s (landscape) and 23 s (portrait) all show the line present. Changed source + both clips synced to the Mac byte-verified; the owner's Mac rebuild (clean + build, Dec 5, 2026) produced the upload copy.

**Publication.** YouTube LIVE Dec 5, 2026 — https://youtu.be/ALm9-5PiEWI. Package prepared the same day (checklist instance, thumbnail + Reel-cover assets, 7 Studio subtitle files — en/fr/es/it/pa/pt/zh, Portuguese a SINGLE unsplit track, no Hindi track); staged as UNLISTED, verified, flipped to Public on the owner's go; appended to playlist PLWO5bX6m1JgA at END, public order verified Ep1 → Ep11 with Ep11 last; Ep10's description gained its "▶ Next episode:" line and Ep10's end screen re-pointed to Ep11; all 7 subtitle tracks published and present in the CC menu. Feed launch (Facebook Reel + profile share, LinkedIn last; TikTok joins the circuit from this launch) stays Wed Dec 30, 2026.


## Capitalization pass — Dec 7, 2026

Series-wide on-screen-text capitalization audit (files/doc-review/capitalization-audit-series-2026-12-07.md): 33 defective strings corrected in this episode's sources (Title Case for titles/headers/diagram titles, sentence case for sentence-style labels, canonical forms). Text-only change — no layout, timing, narration or audio changes. Count includes one same-diagram completion beyond the audit list: “decoded with 601” → “Decoded with 601” (sibling of the flagged “decoded with 709”). Rebuild pending; re-upload of the published episode is HELD (owner decision Dec 7, 2026 — fix everything, do not re-upload yet).
