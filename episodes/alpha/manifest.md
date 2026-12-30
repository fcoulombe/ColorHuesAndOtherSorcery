# What is Alpha? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep58-alpha-script-draft-2026-12-20.md), used
verbatim apart from the two owner-ruled number fixes below. Final
flat position (sections.json, Dec 21, 2026): **Episode 22**, opening
the Alpha Compositing section (22–27) of the 108-episode order,
under the owner's color-first section order adopted Dec 21, 2026.
Card hue: hue(22) = ((22−1)×137.508) mod 360 = 7.7°.

STATUS (Dec 21, 2026): **PREP COMPLETE — render-ready.** Prep-only
mode (owner's pipeline change, Dec 21, 2026 09:58 EST); no finals
built here. All four beats recorded, full timings.json in place,
TAIL_PAD set, all four clips rendered and decode-verified,
subtitles generated (8 tracks + English studio SRT), translated
scripts and chapters.md written, non-syncing files pushed to the
Mac byte-verified.

The draft's narration carried two stale spoken episode numbers:
beat 3 called the Porter-Duff algebra "the subject of Episode
Fifty-One" and beat 4 said "Episode Fifty-Two is devoted to the
difference." The owner's first ruling (Sixty / Sixty-One, for the
pre-color-first order) was applied and recorded, then superseded
the same day by the color-first adoption: Porter-Duff is Episode
24 and premultiplied alpha is Episode 25. Final fix applied Dec 21,
2026: "Episode Twenty-Four" (beat 3) and "Episode Twenty-Five"
(beat 4) in script.md, panels.py, make_clips.py, build_umbrella.py
and all seven translation tables in make_subtitles.py (fr
vingt-quatre / vingt-cinq, es veinticuatro / veinticinco, it
ventiquattro / venticinque, pt-br + pt-pt vinte e quatro / vinte e
cinco, zh 第二十四集 / 第二十五集, pa ਚੌਵੀ / ਪੱਚੀ — spot-checked in
the tables and in the generated SRTs; zero stale forms remain).
Beats 3–4 were re-recorded with the corrected numbers; the stale
Sixty/Sixty-One takes were replaced (current take sizes differ and
the numbers were verified in the fitted timings/subtitles).

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM in script.md and panels.py (4 beats: 1 The Fourth Channel ·
2 Coverage: How Much of the Pixel Is Covered · 3 A Name from an
Interpolation · 4 One Number, Two Ways to Store It; 15/15/8/10
sentences), apart from the two ruled number fixes above. Production
rules honored in the authored visuals: the beat-1 storage roll-call
stays positional-free (PNG/BC7/RGBM episodes air after this
section); PNG = straight alpha; no Pixar claim on screen. Facts are
anchored in source.md. American "color" in all show text.
Sentence-aligned translations for all 7 subtitle languages are
written and validated ([15,15,8,10] per language) inside
make_subtitles.py.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella). Recorded Dec 21,
2026, all four beats in audio-umbrella/: raw 79.44 / 84.72 / 69.68 /
63.80 s. Fitted at ATEMPO 0.92; segments 86.75 / 92.60 / 76.21 /
69.35 s; plain total 324.90 s (334.90 s with the intro card).
TAIL_PAD {1: 0.40, 2: 0.51, 3: 0.47}, identical in panels.py /
make_clips.py / build_umbrella.py and verified against timings.json
by the pad formula (0.73 − (fitted duration − speech_end) = 0.404 /
0.513 / 0.469).

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic, no people, no
readable text): plate-suite.mp4 (dark grading suite — beat 1),
plate-smoke.mp4 (smoke over dark glass — beat 2), plate-panes.mp4
(glass panes — beats 3–4). All four clips rendered, 1280×720,
30 fps: beat 1 (RGBA channel stack + the 0–1 alpha scale) 86.83 s;
beat 2 (coverage grid — a circle over the pixel grid with per-pixel
covered fractions; grid re-fitted after a frame check showed the
first version overflowing the frame bottom) 92.67 s; beat 3
76.30 s; beat 4 69.43 s (segment durations + encoder padding).
Beats 3–4 were rendered in the completion pass (an earlier beat-3
encode died with a 48-byte stub in a daemon restart; deleted and
re-rendered) and both decode cleanly end-to-end (ffprobe + full
ffmpeg decode, no errors). VM render adaptations as in the
neighbouring manifests (this VM only).

## COVER VERIFICATION
Superseded: the earlier verification in this manifest covered the
pre-renumber Episode 58 cards (hue 278.0°). The intro/outro cards
were regenerated for Episode 22 (hue 7.7°) by the Dec 21, 2026
renumber pass, which owns their verification — see that pass's
report.

## SUBTITLES
Generated Dec 21, 2026 by make_subtitles.py: 8 tracks in
subtitles/ (alpha.en/es/fr/it/pa/pt-br/pt-pt/zh.srt) plus the
English studio SRT (alpha.en.studio.srt, +10.000 s intro offset).
Cue counts: en 99, fr 88, es 81, it 84, pt-br 81, pt-pt 81, zh 64,
pa 77. Last plain cue ends 324.902 s, matching the fitted plain
total. Translated scripts written: script.<lang>.md ×7.
chapters.md: 0:00 Intro · 0:10 The Fourth Channel · 1:37 Coverage:
How Much of the Pixel Is Covered · 3:09 A Name from an
Interpolation · 4:26 One Number, Two Ways to Store It.

## TIMINGS note
timings.json is the FULL 4-beat file: sentence counts [15, 15, 8,
10] match script.md exactly, with word-level onsets and per-beat
speech_end (86.022 / 91.870 / 75.478 / 68.891 s). Produced with the
VM memory fallback (faster-whisper base, word timestamps), stated
honestly in the file's "source" field. A standard-model re-run of
make_timings.py refreshes the anchors in place if ever wanted; no
other input depends on it.

## DEVIATIONS FROM THE DRAFT
Only the two owner-ruled spoken episode numbers (see STATUS):
"Fifty-One" → "Twenty-Four" and "Fifty-Two" → "Twenty-Five",
applied to the English script and all seven translations. Nothing
else deviates.

---

## RESTRUCTURE — Dec 23, 2026 (owner-approved)

Implemented the approved proposal `files/doc-review/ep22-restructure-proposal-2026-12-23.md` (François's critique Dec 23, 2026: the episode opened with a definition — alpha as storage, then coverage — instead of the phenomenon; approved 17:18 EST, including cutting the old Beat 2).

**What changed**
- Script replaced verbatim with the approved text: 785 → **529 words**. Beat 1 "Blending: Two Pictures in One Pixel" (NEW — the blend in action: glass over a landscape, a window over the desktop, the pixel magnifier, the 0→1 scale); Beat 2 "More Than a Transparency Dial" (glass/smoke/shadow + the storage material compressed from old Beat 1); Beat 3 "A Name from an Interpolation" (title survives; the film-matte passage from old Beat 2 now opens the beat; the Wallace 1981 sentence is CUT — first restore candidate if length is ever revisited); Beat 4 "One Number, Two Ways to Store It" (title survives; two coverage phrasings reworded — "half covered" → "only half there", "scaled by the coverage" → "scaled by its alpha"; the closing stack-order question survives VERBATIM — Ep23's beat 1 answers it).
- The coverage beat is OUT of this episode: Ep24 founds the four-region coverage geometry itself (verified: it never cited Ep22), and the new Ep105 "What is Alpha-to-Coverage?" gives the geometric reading its full treatment.
- source.md revised to match (coverage anchor rewritten; Wallace 1981 kept as an anchored fact / restore candidate).
- Narration re-recorded whole, all four beats (Rueful Umbrella, same pipeline). ASR verification (faster-whisper small, independent pass): word similarity beat1 0.980, beat2 0.996, beat3 0.961, beat4 0.945 — every diff an ASR artifact (color spelling, letter forms, proper names); beat 4's closing "Painters answered that centuries before computers" confirmed by a targeted word-timestamped re-ASR.
- timings.json re-derived (faster-whisper small, word timestamps — see its source field) and re-verified against the audio: every sentence start matches the ASR alignment exactly. New TAIL_PAD {1: 0.38, 2: 0.47, 3: 0.45} in panels.py / make_clips.py / build_umbrella.py.
- Clips: beat 1 FULL visual rework (real numpy over-blend of the panes plate over the suite plate; programmatic window composited as a real RGBA layer; magnifier inset whose Front/Mix/Back values are block-averaged from the frame arrays — frame check: 0.55×(8,113,121) + 0.45×(37,89,130) = (21,102,125), exactly the displayed mix; the α scale sweep drives the actual blend); beat 2 FULL visual rework (glass = uniform-α panes blend, smoke = its own luminance as the alpha field, shadow = soft black alpha field, all computed per frame over the suite backdrop; then the channel stack timed to the spoken color words and the 256-step scale + RGBA chip); beat 3 re-rendered with the film-matte opening scene (element + its derived matte, sprocket-holed frame; Wallace chip removed; Porter & Duff chip now at the beat's last sentence); beat 4 re-rendered (concept unchanged; "scaled by its alpha" sub-line; closing band on the stack-order sentence). All four clips full-decode clean; frame-grabs checked at every key moment against the spoken lines.
- Subtitles regenerated in all tracks from the new tables (make_subtitles.py rewritten; surviving sentences keep their Dec 21, 2026 translations verbatim): EN 67, FR 58, ES 55, IT 58, PT-BR 56, PT-PT 56, ZH 46, PA 57 cues + EN studio (+10 s). New Beat 1 opening spot-checked in EN and FR. The 7 translated scripts regenerated.
- chapters.md regenerated: 0:10 Blending: Two Pictures in One Pixel · 0:54 More Than a Transparency Dial · 1:42 A Name from an Interpolation · 2:47 One Number, Two Ways to Store It.

**Durations (old → new)**
- Per-beat segments: 86.83 / 92.73 / 76.30 / 69.37 → **43.69 / 48.03 / 65.14 / 63.35 s**
- Plain total: 325.2 → **220.21 s** · Landscape-with-intro-outro: 341.93 → **expected 237.21 s** (Mac rebuild pending at the time of this note)

**State:** production inputs complete on the VM; non-syncing files pushed to the Mac byte-verified; clips + .py files verified on the Mac. François's Mac rebuild of `alpha` produces the new final; the staging package (publishing/staging/alpha-section/ep22-alpha/) is refreshed with the new subtitles/chapters and marked PENDING REBUILD — its video is still the old cut and must not be uploaded. The staged unlisted upload is replaced after the Mac build, via the publishing chat.
