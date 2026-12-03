# Episode 2 — What's a Color Model — build manifest

Originally Episode 1 of the Color Fundamental arc; with the Intro episode
produced Nov 25, 2026, series order is: 1 Intro, 2 What's a Color Model.
Run `python3 build.py` here to rebuild every output into `out/`. The rebuild
reproduces the delivered v2 landscape / v3 portrait-native episodes from the
archived assets (same method, same assets; encodes may differ in bytes).

## Inputs
- `script.md` — the 3-minute script (copied from
  `files/color-model-episode-3min-script.md`).
- `clips/chN.mp4` — generated source clips (1280x720, ~10 s). Archived
  because re-generating from prompts will not produce identical clips.
  Exact generation prompts were not recorded at the time (Nov 25, 2026);
  the clips themselves are the source of truth. Chapter topics:
  1 model = math tuple · 2 RGB additive · 3 additive vs subtractive ·
  4 color depth · 5 quantization (staircase) · 6 banding (v2, no presenter —
  v1 had a generated presenter with broken lip-sync and was replaced).

  CLIP RENUMBERING (Nov 25, 2026, owner-reported defect): the clip files
  were numbered in generation order, not narration order, so chapters 3–5
  each showed the wrong clip (additive/subtractive narration played over
  the bit-depth video, etc.). Fixed by rotating the files: old ch4
  (additive vs subtractive) → ch3, old ch5 (color depth) → ch4, old ch3
  (quantization) → ch5. build.py pairs clips/chN.mp4 with audio/chN.mp3 by
  number, so the files now match the narration chapters. Portrait panels
  were checked: they were already drawn in narration order (ch3 Venns,
  ch4 bit-depth table, ch5 staircase) and needed no change.
- `audio/chN.mp3` — TTS narration, Helio (avocado_v2:MAI_03).
- `panels/chN.png` / `panels/chN.ass` — portrait frames + captions, drawn
  and timed by `panels.py` (copied from build-tools/portrait_native_frames.py;
  the .ass timings match these exact narration lengths).
- Series assets (shared, `../../episode/`): stings, cover, dub track.

## Known imperfection (accepted)
Chapter 2's clip is busy and its on-screen numbers do not always match the
narration. Kept as delivered.

## Retrofit — topic headers + on-screen text (Nov 25, 2026)

Per the owner's visual standards (after the Episode 3 feedback), this
episode was retrofitted by `overlays.py` (data + PIL rendering + ffmpeg
overlay pass, wired into build.py). NO durations changed — overlays sit
ON the existing segments and audio is stream-copied, so the finished
7-language subtitle tracks stay in sync.

Landscape: each chapter opens with a topic header (~2.9s, top-left
block: "EPISODE 2 · CHAPTER n OF 6" + title + orange rule), then brief
supporting-text chips (bottom-left, ~4.6s each) timed to the narration
by word share. Headers: 1 "A color model is math" · 2 "RGB: three
primaries" · 3 "Additive vs subtractive" · 4 "Color depth: allowed
numbers" · 5 "Quantization: the staircase" · 6 "Banding: when steps
show". Support chips include: "e.g. red = (255, 0, 0)", "levels per
channel = 2^n", "8 bits = 256 levels · 0–255", "16 bits = 65,536
levels", "24-bit color ≈ 16.7 million colors", "4 bits · 16 steps —
banding" (full list in overlays.py SUPPORT).

Portrait redesign (same date, owner correction after watching
Episode 1's old portrait cut): the persistent designed panel is GONE.
The clip now fills the frame — blurred/darkened fill behind a
full-width centred clip — with burned-in captions. Chapter 1 opens
with the episode-title banner ("What's a Color Model", 0–2.9s)
followed by the chapter's topic banner (3.0–5.6s); every other chapter
opens with its topic banner (0–2.9s). Support chips appear as brief
overlays only. panels/chN.png are kept as still assets but are no
longer composited into the portrait video.

## Retrofit build completion + verification (Nov 26, 2026)

The retrofit build was interrupted twice (worker lost to an
infrastructure error, then a runtime restart truncated two files).
Repairs made while finishing: `out/seg/seg3.mp4` and `out/seg/seg2r.mp4`
were found with missing moov atoms (truncated mid-write) — seg3 was
rebuilt from the renamed clips/ch3.mp4 and the chapter-2 landscape
overlay was redone. All remaining stages (landscape overlays ch2–6,
concat, portrait segments, portrait overlays, concat, sting/title/
outro joins) were then completed with the exact build.py commands;
build.py itself is unchanged and remains the canonical from-scratch
rebuild path.

- Durations unchanged (subtitles stay in sync): landscape 169.82s,
  portrait-native 169.82s, with-intro 178.35s / 178.36s,
  with-intro-outro 184.36s / 184.36s.
- Chapter-order frame check on the ASSEMBLED files (the defect that
  shipped once): ch1 header "A color model is math" over the
  math-mapping clip; ch2 "RGB: three primaries" over the RGB clip;
  ch3 "Additive vs subtractive" over the additive/subtractive clip
  ("Two families: add light, or take it away") with the SUBTRACTIVE
  support chip mid-chapter; ch4 "Color depth: allowed numbers" over
  the color-depth clip; ch5 "Quantization: the staircase" over the
  quantization clip; ch6 "Banding: when steps show" over the banding
  clip. Portrait checked the same way (episode-title banner, then
  ch1 topic banner; ch3 banner over the additive/subtractive clip;
  ch5 mid-chapter shows the "smooth slope → staircase" chip, no
  persistent panel). All six chapters match their narration in both
  orientations.
- Audio: all six outputs stereo, 48000 Hz; silencedetect scan
  (≥20s spans below −50 dB) found zero silent windows in every output.

- Nov 26, 2026 (user direction): Chapter 3 rewritten — no longer "two families". New framing: lots of different models, quick list (HSV, YCbCr, LMS), then additive vs subtractive pointing at RGB and CMYK. Narration re-recorded with Rueful Umbrella (ch3.mp3 40.92 s raw, segment 44.48 s; episode total now 191.92 s). Chapter retitled "Many kinds of models" in script/panels/overlays/subtitles; all 7 subtitle languages re-aligned (9 sentences, 42 cues total); panels/ch3.ass + ch3.png regenerated; a list support chip added in overlays. Old take preserved as ch3-two-families.bak.mp3.

- Capitalization pass (Nov 26, 2026, visual standard 11): sentence case applied to 9 on-screen strings (overlays.py support chips + panels.py). Sources fixed only; plain cuts/joins rebuild via the local build_all.

- Nov 27, 2026 (owner direction — four fixes + sub-section title audit; verified on the VM at segment level under the hybrid workflow, full build on the owner's Mac):
  1. Ch2 opening line: "The model you use every day is R G B" -> "The model behind every screen is R G B" (the old line assumed the viewer's everyday model; for print people that is CMYK). Re-recorded with Rueful Umbrella (ch2.mp3 28.44 s raw, segment 30.91 s; old take preserved as ch2-pre-screen.bak.mp3), ASR-verified word-exact; sentence updated in script.md / panels.py / overlays.py / make_subtitles.py and all 7 subtitle languages.
  2. Ch3 is now a directed THREE-PART sequence in build_umbrella.py (ch3_fc + loop_chain), no alternation: clips/ch3-catalogue.mp4 (new generated clip — HSV solid, photo splitting into luma + chroma layers, LMS cone-response curves) under the model listing; the additive/subtractive diagram (clips/ch3.mp4 [0, 7.833 s) — the paint shot starts at the file's own internal cut, frame 188) held CONTINUOUSLY under "Some are additive ... the printer's inks"; the paint shot (ch3.mp4 [7.833 s, end], slowed 2.5x) ONCE under "Real paint is messier ...". Switch points by narration word share (98 words): catalogue->diagram 36/98 = 16.34 s, diagram->paint 80/98 = 36.31 s; 0.8 s crossfades at both joins. clips/ch3.mp4 itself is unchanged. Verified from the rebuilt seg3: catalogue @8 s, diagram @26 s, paint @40 s (portrait pseg3 checked too).
  3. Ch6 banding demo rebuilt programmatically (make_ch6_demo.py -> clips/ch6.mp4; old clip preserved as clips/ch6-pre-stepdown.bak.mp4): ONE synthetic sky quantized exactly per channel at 8 -> 7 -> 6 -> 5 -> 4 bits (no more 1-bit endpoint), step starts 0 / 11.00 / 12.60 / 14.20 / 15.80 s (word share with a 1.6 s minimum hold), readout "N bits - M levels" top-right. Narration rephrased to walk down the same steps and re-recorded (ch6.mp3 30.77 s raw, segment 33.44 s; old take ch6-pre-stepdown.bak.mp3), ASR-verified; the three changed sentences re-translated in all 6 languages. Ch4's "One bit per component gives two values: zero or one" deliberately untouched (it explains counting values, not usage). Ch5's staircase clip audited and left unchanged.
  4. Sub-section titles (series audit): on-screen headers now use the EXACT manuscript names — ch2 "RGB Color Model", ch4 "Color Depth" (aligned in overlays.py HEADERS, panels.py TITLES, make_subtitles.py TITLES and script.md headings so the sources cannot diverge); ch3 gained timed mid-beat titles at their narration moments (overlays.MID_TITLES, header style, 3.6 s, both orientations): "Additive Color" 16.17 s, "Subtractive Color" 22.01 s, "CMYK Color Model" 29.65 s. The ADDITIVE/SUBTRACTIVE support chips that stood in for titles were removed. HEADER_DUR 2.9 -> 3.6 s (Ep1 pattern).
  Episode plain total is now 196.41 s (was 191.92 s; ch2's new take runs longer). Subtitles regenerated (42 cues x 7 languages, counts identical); panels/ch1..ch6.ass regenerated against the new segment durations (fix_ep2_captions.py). VM did NOT run the full plain/joined encodes (hybrid workflow): the Mac build_all exercises the concat joins, the remaining portrait segments and join_umbrella's subtitle embedding for the first time.

- Nov 28, 2026 (format pass — Ep2 brought up to the current Ep1 standard; verified on the VM at segment level, full build on the owner's Mac):
  1. Caption position (social safe zone): caption_sys.py CAP_MARGIN_V and the .ass Cap style MarginV both 54 -> 330 (the two values stay equal; splitting algorithm, Inter SemiBold font and rounded-box style untouched). panels/ch1..ch6.ass regenerated with fix_ep2_captions.py. Verified through the real portrait build path (build_umbrella.py's exact filter chain on seg1): the CapBox drawing bottom edge sits at y=975 of 1280, i.e. 305 px above the frame bottom, so the whole caption box clears the bottom-300px Reels/TikTok/Shorts UI zone; grabs in verify-cappos/ (grab-b1-reelszone.png shows the box fully above the shaded zone).
  2. Portrait intro card regenerated with build-tools/make_intro_cards.py (fixed shared layout): the whole title block now ends at y=897 of 1280 (acrostic 548-794, rule 796-800, credit 826-850, episode title 871-897) — at/above the y=920 standard, 383 px clear of the bottom. Grab in verify-introcard/settled-7s.png. The landscape card regenerated byte-identical (layout unchanged).
  3. join_umbrella.py confirmed already carrying the ending hold+crossfade (join_with_outro, tpad clone + xfade 0.8, aresample=48000:async=1) — byte-identical to Ep1's (md5 5bc7633d...); no change needed.
  Mac build note: clear the segment caches first (rm -f out/seg/*.mp4 out/pseg/*.mp4 for this episode) or the build will reuse the old-margin portrait segments.

- Nov 28, 2026 (title-first intro card rollout — owner approved the Ep1 pilot): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py. Hues NOT applied — the EPISODE_HUES demo table was zeroed for production, so the cards stay series orange pending the owner's hue verdict. Portrait settled frame (verify-introcard-v2/settled-7s.png) verified by bright-band scan: episode title is the topmost/strongest text (title glyphs y 478-592, above the acrostic at 631-843), and the whole block (title + acrostic + credit) ends at y=897 of 1280 — at/above the y=920 social-safe-zone standard. Cards are static inputs feeding only the join — no cache-clear needed; the episode picks the new card up on its next build. The series outro was mirrored to the new layout at the same time (see Context.md).

- Nov 28, 2026 (per-episode hue — GOLDEN-ANGLE system, owner-approved and applied): intro cards (landscape + portrait) regenerated with build-tools/make_intro_cards.py; this episode's hue rotation is 137.5° (accent lands at ~165.9° per the approved demo measurement). Verified on the VM: cards 10.00 s, portrait block ends at y=897, settled portrait frame PIXEL-IDENTICAL to the approved golden-angle demo render (episodes/ep1-intro/verify-huedemo-golden/cards/). Cards feed only the join — no cache-clear needed; the episode picks the hued card up on its next build. The series outro remains shared series orange (all joins hard-reference the shared outro asset; per-episode outros not wired — see Context.md).

- Nov 28, 2026 (per-episode HUED OUTRO — owner ruled "Hue the outros per episode too"): outro-card-landscape.mp4 + outro-card-portrait.mp4 generated in this folder by build-tools/make_outro_cards.py — the shared series outro video hue-rotated by this episode's golden-angle rotation (137.5°), silent audio stream-copied. Verified: 6.000 s, max volume −91 dB, settled-frame hue matches the approved demo's landed hue, portrait credit bottom y=897. join_umbrella.py uniformly patched (all 17 still byte-identical) to prefer the episode-local outro card and fall back to the shared outro when absent. Outros feed only the join — no cache-clear needed; the episode picks the hued outro up on its next build.

- Nov 28, 2026 (bit-depth section rework — owner feedback after watching Ep2: the section "is still not very clear"; too much time on extreme low quantization, and the 8→4 descent named 7/6/5 with no visible change; plus direction to cut the confusing 1-bit footage and cover its time with the demo):
  1. Ch5 clip REPLACED: the generated clip (baked-in errors — "1 bits / 4 levels" arrow, garbled pseudo-text sidebar, nonsense staircase; backed up as clips/ch5-gen.bak.mp4) is gone. New clips/ch5.mp4 is programmatic (make_ch5_graph.py): the sampling curve — a sunset band with one value slice (0.40–0.52) bracketed and magnified into a graph; the smooth curve draws in (0.3–3.6 s), the true 8-bit staircase snaps onto it (9.6–10.9 s), three samples show rounding to the nearest step with their tread lit (14.2/15.3/16.4 s), readout "8 bits · 256 levels" appears at 18.2 s, and on "Fewer bits, coarser steps" (23.54 s) staircase + band + readout drop to 4 bits / 16 levels together. This supersedes the Nov 27 note "Ch5's staircase clip audited and left unchanged".
  2. Ch6 demo REBUILT (make_ch6_demo.py rewritten; previous synthetic-sky version backed up as clips/ch6-sky-v1.bak.mp4): a real landscape PHOTO (assets/sunset-senkaku.jpg — "Sunset Senkaku" by soica2001, Wikimedia Commons, public domain) with a large smooth sky + a synthetic sunset GRADIENT RAMP beneath it, both quantized with the same exact per-channel rounding. Steps now land EXACTLY on the spoken numbers — ASR word timestamps (faster-whisper small.en; segment time = raw/0.92): 7 bits at 8.826 s, 6 at 10.130 s, 5 at 11.152 s, 4 at 12.196 s. Holds: 8 bits 8.8 s, 7/6/5 ≈ 1.0–1.3 s each, 4 bits held 21.2 s to the end, covering "banding, or posterization" and the recap (no 1-bit or sub-4-bit state is ever shown). Readout top-right updates at every step. Numeric frame-diff verification: the five states are monotonically distinct (mean abs diff vs the 8-bit state 0.71/1.34/1.98/3.56), each boundary switches within ±0.06 s of its spoken word, and the 4-bit hold is pixel-stable.
  3. Nothing else touched: narration, captions (.ass), overlays, intro/outro cards and the join are unchanged; both clips are exactly their segment lengths (ch5 25.700 s, ch6 33.443 s), so segment durations and the 196.41 s plain total are unchanged. Test-rendered through the real Ep2 landscape + portrait chains (harness in verify-bitdepth/build_test_segs.py; grabs in verify-bitdepth/: five ch6 states, ch5 graph states, land/port frames — portrait captions confirmed at MarginV 330). NOTE: overlays.py's apply_port currently crashes (see Context.md note) — that is the portrait-title rollout's file, not this rework; the portrait composite + captions were verified from the pre-overlay portrait segments.
  Mac build note: segments are stale after a clip change — run `python3 clean_all.py ep2-whats-a-color-model` then the PATH-prefixed build_all.py line.

- Nov 28, 2026 (ch4 clip replaced — owner: "Fix ch4 the same way now", extending the bit-depth section rework): clips/ch4.mp4 was the last generated clip in the episode carrying baked defects (verified from frame grabs in verify-ch4/old/): the 10 s clip is dominated by "1 bit — 2 values" LED panels and loops ~3.4× across the chapter; its mid-section text is garbled/distorted ("8 bits — 256 values" with warped glyphs, a mashed "Total Colors = 8+8+8 256= 24-bit color"), and the channel panels duplicate (two BLUE cards). Replaced by a programmatic visual (make_ch4_depth.py; the generated clip is backed up as clips/ch4-gen.bak.mp4):
  1. Act 1 — values per component: a red component track starts smooth; the tick comb of allowed values fades in on "In a computer" (2.20 s); from "each component" (3.37 s) a marker snaps between integer values under a readout chip ("R = 128" …); "That limit is the color depth" lands under the track at 7.24 s. Then the panels.py values table builds row by row, each row on its spoken number (ASR word timestamps, faster-whisper small; segment time = raw/0.92): "1 bit · 2 values · 0 – 1" at 9.54 s, "8 bits · 256 values · 0 – 255" at 14.28 s, "16 bits · 65,536 values · 0 – 65,535" at 20.52 s — density combs of 2 dots / 64 ticks / 256 ticks, accent outline on the row being spoken. The 1-bit material is exactly one table row — no 1-bit panels or footage anywhere.
  2. Act 2 — the compounding: on "Add all three components" (24.13 s) a 0.6 s crossfade to three channel cards (R / G / B, each "8 bits · 256 values", staggered in). "8 + 8 + 8" appears on "eight bits each" (26.11 s) and completes to "8 + 8 + 8 = 24-bit color" on "24-bit" (28.00 s); "256 × 256 × 256" appears at 29.10 s and completes to "= 16,777,216" on "16.7" (30.24 s) while a colour-swatch mosaic fills in beneath; "≈ 16.7 million possible colors" lands at 31.35 s.
  3. Nothing else touched: narration, captions (.ass / caption_sys.py), overlays.py, build_umbrella.py, intro/outro cards and the join are unchanged; the new clip is exactly segment length (33.533 s vs the 33.522 s target — inside the build's passthrough tolerance), so segment durations and the 196.41 s plain total are unchanged. Verified through the real Ep2 chains (harness in verify-ch4/build_test_segs.py; grabs in verify-ch4/: land4-2/12/32.5, port4-17/32.5, stills): the full correct equation renders, no garbled text, no 1-bit panels, portrait captions at MarginV 330, persistent "Color Depth" portrait header in place. NOTE: overlays.py's apply_port ran CLEAN end-to-end in this harness (33.533 s out) — the overlays.py on disk (mtime Nov 28 15:20 UTC) already carries the _apply args-loop fix that the Context.md ⚠️ note (15:07 UTC state) was waiting for.
  Mac build note: this folds into the already-required rebuild — `python3 clean_all.py ep2-whats-a-color-model` then the PATH-prefixed build_all.py line (segments are stale after the clip change).

- Nov 28, 2026 (French dub recorded — Savvy Trinket): full Ep2 French dub recorded with Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k), the owner's French voice pick (Nov 27, 2026; see ep1-intro/dub-fr/casting-fr.md), replicating the Ep1 dub-fr pipeline end to end. Spoken script in dub-fr/spoken-script.fr.md (adapted from script.fr.md: acronyms as spaced letter names — "R G B", "H S V", "Y C b C r", "L M S", "C M Y K"; em dashes to colons/commas; numbers already in words), per-chapter texts in dub-fr/texts/, raw takes in dub-fr/raw/, atempo fits in dub-fr/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-fr/fitted/. QC: faster-whisper (small, fr) sentence-exact on all 6 chapters (the digit-rendered numbers in ch4/ch6 verified value by value against the script), no silences >1.2 s, exact voice ID on every take, no false starts or repeats. Tempo fits (FR raw / EN raw): ch1 0.968, ch2 0.979, ch3 0.988, ch4 1.044, ch5 1.130, ch6 1.044 — all inside the ~0.95–1.15 comfort band; fitted durations match the English audio-umbrella files within 11 ms. Studio track: dub-fr/ep2-whats-a-color-model-french-audio-track.m4a (AAC 128k, 48 kHz stereo, language fra), assembled to the published English final's structure — the final's own sting under the 10 s card, each chapter rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent 7 s tail — 213.500 s, exactly the published final's duration; integrated −15.98 LUFS incl. sting, narration windows −18.9…−19.4 dB mean volume, spot ASR confirms ch3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Spanish dub recorded — Determined Lighthouse): full Ep2 Spanish dub recorded with Determined Lighthouse (avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k), the owner's Spanish voice pick (Nov 29, 2026; see ep1-intro/dub-es/casting-es.md), replicating the Ep1 dub-es pipeline end to end. Spoken script in dub-es/spoken-script.es.md (adapted from script.es.md: acronyms as spaced letter names — "R G B", "H S V", "Y C b C r", "L M S", "C M Y K"; the ch6 em dashes to commas; numbers already in words; neutral tú register as in the source), per-chapter texts in dub-es/texts/, raw takes in dub-es/raw/, atempo fits in dub-es/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-es/fitted/. QC: faster-whisper (small, es) sentence-exact on all 6 chapters (the digit-rendered numbers in ch4/ch6 verified value by value against the script), no silences >0.9 s, exact voice ID on every take, no false starts or repeats. Tempo fits (ES raw / EN raw): ch1 0.983, ch2 0.907, ch3 0.964, ch4 1.082, ch5 1.076, ch6 0.988 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 16 ms. Studio track: dub-es/ep2-whats-a-color-model-spanish-audio-track.m4a (AAC 128k, 48 kHz stereo, language spa), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each chapter rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent ~7 s tail — 213.500 s, exactly the published final's duration; integrated −15.93 LUFS incl. sting, narration windows −18.6…−19.0 dB mean volume, spot ASR confirms ch3 in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.

- Nov 30, 2026 (Italian dub recorded — Affectionate Suitcase): full Ep2 Italian dub recorded with Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), the owner's delegated Italian voice pick (Nov 30, 2026; audition #1 — see ep1-intro/dub-it/casting-it.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-it/spoken-script.it.md (adapted from script.it.md: acronyms as spaced letter names; em dashes to colons/commas; "R G B", "H S V", "L M S", "C M Y K", "Y C b C r" (the dub-fr spelling); digits already in words in the source), per-beat texts in dub-it/texts/, raw takes in dub-it/raw/, atempo fits in dub-it/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-it/fitted/. Studio track assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each beat rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent tail. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
 QC: faster-whisper (small, it) sentence-exact on all 6 chapters (ch4's bit-depth values and ch6's staircase counts verified value by value), no silences >0.9 s, exact voice ID on every take. Tempo fits (IT raw / EN raw): ch1 1.037, ch2 0.910, ch3 1.072, ch4 1.114, ch5 1.073, ch6 0.991 — all inside the 0.85–1.15 comfort band, no retakes needed. Studio track: dub-it/ep2-whats-a-color-model-italian-audio-track.m4a (AAC 128k, 48 kHz stereo, language ita) — 213.500 s, exactly the published final's duration; integrated −15.95 LUFS incl. sting, spot ASR confirms ch3 in its window.

- Nov 30, 2026 (Portuguese dub recorded — Adoring Flower): full Ep2 Portuguese dub recorded with Adoring Flower (avocado_v2:vd3_vd2_r82_rep5k_2290_v068_28k_g5k), the delegated Portuguese voice pick (Nov 30, 2026; audition #6 — the only candidate whose audition fit, 0.947, sat inside the comfort band, while the entire male bench fit 1.164–1.323; see ep1-intro/dub-pt/casting-pt.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-pt/spoken-script.pt.md (adapted from script.pt.md: acronyms as spaced letter names — "R G B", "H S V", "Y C b C r", "L M S", "C M Y K"; em dashes to colons/commas; numbers already in words in the source), per-chapter texts in dub-pt/texts/, raw takes in dub-pt/raw/, atempo fits in dub-pt/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-pt/fitted/. QC: faster-whisper (small, pt) sentence-exact on all 6 chapters (ch4's bit-depth values — 256 values, 65 mil, 24 bits, 16,7 milhões — and ch6's bit steps verified value by value; Whisper renders the spoken number-words as digits), no silences >0.52 s, exact voice ID on every take. Tempo fits (PT raw / EN raw): ch1 0.886, ch2 0.992, ch3 0.966, ch4 1.017, ch5 1.046, ch6 0.991 — all inside the 0.85–1.15 comfort band, no speed rescues needed. Studio track: dub-pt/ep2-whats-a-color-model-portuguese-audio-track.m4a (AAC 128k, 48 kHz stereo, language por), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each chapter rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc), silent 7.1 s tail — 213.500 s, exactly the published final's duration; 3,334,323 B; integrated −15.90 LUFS incl. sting. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
- Nov 30, 2026 (Chinese dub recorded — Deliberate Pillar): full Ep2 Chinese (Simplified, Mandarin) dub recorded with Deliberate Pillar (avocado_v2:vd2_exacting_pillar), the delegated Chinese voice pick (Nov 30, 2026; see ep1-intro/dub-zh/casting-zh.md), replicating the dub-fr/dub-es pipeline end to end. Spoken script in dub-zh/spoken-script.zh.md (adapted from script.zh.md: Simplified Chinese used as written — Latin tokens stay as Latin tokens, "RGB", "HSV", "YCbCr", "LMS", "CMYK"; NO spaced-letter respelling, unlike FR/ES; numbers in words as in the source), per-chapter texts in dub-zh/texts/, raw takes in dub-zh/raw/, atempo fits in dub-zh/fitted-prenorm/, per-beat loudnormed fits (−16 LUFS class) in dub-zh/fitted/. This voice derails often on full-beat Chinese takes, so four chapters needed rescue: ch1 re-recorded at TTS speed 126 (fit 0.950); ch2, ch3 and ch4 rebuilt from ASR-verified sentence/fragment takes (pieces in raw/ch2-groups/, raw/ch3-sentences/, raw/ch4-sentences/) — ch2's "全为最大值就是白色。" code-switched at 最大值 in every larger take and was spliced from fragments "全为" + "最大值就是白色。"; ch3's "YCbCr 把亮度和颜色分开，用于视频。" stuttered in the group take; ch4's sentence 2 stopped mid-sentence in every take and was fixed with a one-character spoken-form adaptation, "取值的集合" for "取值集合", recorded clean in one take (the only wording change in the five Chinese dubs). QC: faster-whisper (small, zh) sentence-exact on all 6 chapters after repair (verification notes appended to dub-zh/asr-raw.log; ch4/ch6 numbers verified value by value), no silences >0.9 s in the final raws, exact voice ID on every take. Tempo fits (ZH raw / EN raw): ch1 0.950, ch2 0.985, ch3 1.121, ch4 1.032, ch5 1.107, ch6 1.098 — all inside the 0.85–1.15 comfort band; fitted durations match the English audio-umbrella files within 13 ms. Studio track: dub-zh/ep2-whats-a-color-model-chinese-audio-track.m4a (AAC 128k, 48 kHz stereo, language zho), assembled to the published English final's structure — the episode's own intro-card sting under the 10 s card, each chapter rendered through the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc compressor/loudnorm), silent 7.3 s tail — 213.500 s, exactly the published final's duration; 3,329,787 B; integrated −15.99 LUFS incl. sting, spot ASR confirms ch4 (with the adapted sentence) in its window. NOT uploaded anywhere — the YouTube Studio upload happens from the main chat.
