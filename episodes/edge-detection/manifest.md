# What is Edge Detection? — manifest (built; trimmed and rebuilt Dec 30, 2026)

## TRIM AND REBUILD — Dec 30, 2026 (supersedes the PREP-ONLY state below)

Owner ruling Dec 30, 2026, 02:45 EST: "Trim and rebuild Ep116 and
Ep118." Narration trimmed 791 → 630 words per
files/doc-review/convolution-prep-2026-12-29.md (the divide-by-8
aside and beat 4's downstream passage cut; fact check found every
claim correct — no fact fixes), then a further 12-word micro-trim
(→ 618) after the first takes projected 301.1 s. All four beats
re-recorded (Rueful Umbrella; beats 1/2/4 re-recorded again for
the micro-trim); timings.json re-derived with faster-whisper
**small** (the Dec 21 tiny fallback is gone); subtitles
regenerated in all 8 tracks; make_clips anchors remapped.
Records defect fixed: the pt-PT subtitle track, previously
byte-identical to pt-BR, was regenerated as genuine European
Portuguese (32 of 37 sentences differ). Visual fixes at build
(the Dec 29 audit's 5 sites, all frame-verified): top band added
under the beat-1 report headline and the beat-4 final headline,
beat-2 family rows respaced so the closing caption clears the
Sobel grid, beat-3 direction label shrink-to-fit (was clipped at
the right edge), pipeline/Canny chips shrink-to-fit (labels
overflowed their boxes), closing line shrink-to-fit; the
divide-by-8 chip was removed with its sentence, and the final
scene's headline now reads "Every Kernel So Far Has Been Fixed".
Cards unchanged (v2 title-only, verified from the rendered
finals). New finals (Mac masters, mirrored to this folder's
out/): landscape-with-intro-outro 294.30 s,
portrait-native-with-intro-outro 294.40 s, 8 subtitle tracks
each — under the 300 s gate. Pre-trim masters and sources are
backed up in files/hidden_files/gaussian-blur-edge-
detection-trim-backup-2026-12-30/ (MD5SUMS.txt, 153 files).
Staging package refreshed: files/publishing/staging/convolution-
section/ep118-edge-detection/ (16 subtitle files, studio set
derived +10.000 s and byte-verified against the shipped
en.studio.srt; measured chapters; both chains on placeholders —
Previous Sharpening pending Ep117's ruling, Next Bilateral
Filter).


Goal: this episode must be re-creatable from scratch from this folder.
PREP-ONLY state (owner pipeline change, Dec 21, 2026, 09:58 EST):
every production INPUT is complete and verified in this folder, and
the build STOPPED before build_umbrella.py / join_umbrella.py.
NO finals were produced; nothing for this episode exists in
files/out/. To finish: run `python3 build_all.py edge-detection`
(or this folder's build.py) on the Mac — build_umbrella.py →
make_subtitles.py → join_umbrella.py — which consumes the inputs
below exactly as they sit.

Episode: **107**, Convolution section (104–108), between
"What is Sharpening?" (106) and "What is a Bilateral Filter?" (108).
Card hue: hue(107) = ((107−1)×137.508) mod 360 = **175.8°**
(applied automatically via build-tools/sections.json).

## SOURCE / SOBEL VERIFICATION
Narration is the owner-approved draft
(files/doc-review/ep107-edge-detection-script-draft-2026-12-20.md)
used VERBATIM — 791 words, 4 beats (11/11/9/11 sentences):
1 Is Sobel a Filter? · 2 Measuring Change · 3 Sobel's Two Grids ·
4 From Numbers to Edges.
Sobel claims re-verified Dec 21, 2026 (coordinator pre-check)
against Wikipedia's "Edge detection", "Image derivatives",
"Separable filter", "Irwin Sobel" and "Canny edge detector"
articles — CONFIRMED, no contradiction (full note in source.md).
On-screen grids match the NARRATION's textbook form:
Gx = [[-1,0,+1],[-2,0,+2],[-1,0,+1]] (right column positive;
frame-verified from clips/beat3.mp4), Gy its transpose.
American "color" throughout; Title Case headers.

## NARRATION (recorded, in audio-umbrella/)
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat,
recorded Dec 21, 2026 with build-tools/umbrella_record.py:
beat1 70.92 s / 1,155,812 B · beat2 74.44 s / 1,212,260 B ·
beat3 89.88 s / 1,459,172 B · beat4 88.40 s / 1,435,748 B.
Loudness normalization is applied by build_umbrella.py's measured
loudnorm chain at build time (−16 LUFS / TP −1.5, series chain);
TAIL_PAD {1: 0.45, 2: 0.43, 3: 0.47} was set from the ASR-measured
fitted tails (0.28/0.30/0.26 s) so every join carries ≈0.73 s of air,
and is mirrored in panels.py and make_clips.py.
Fitted segment durations: 77.54 / 81.34 / 98.17 / 96.09 s;
plain-cut total 353.13 s; chapters.md written (0:10 / 1:27 / 2:48 /
4:27 beat starts after the 10 s intro card).

## TIMINGS (timings.json)
Sentence/word onsets for all 4 beats (speech ends fitted:
76.80 / 80.61 / 97.44 / 95.65 s). DEVIATION, flagged: the series'
faster-whisper "small" model was OOM-killed twice by VM-wide
memory contention (dozens of parallel episode builds); timings
were produced with the "tiny" model through the same
make_timings.py alignment code, the timings.json source field
says so, and the ASR cache was cleared so a "small" re-run on the
Mac regenerates cleanly.

## VISUALS (clips/beat1–4.mp4, rendered)
make_clips.py renders a dark synthetic scene and computes the
Sobel Gx/Gy/magnitude in numpy with the narration's exact grids;
beats cover the convolution-vs-sampling distinction, the
[-1 0 1] derivative / Prewitt / Sobel family, the two grids +
separability + divide-by-8 + magnitude/direction, and
threshold/thinning/Canny/Marr–Hildreth. Clip durations
77.63 / 81.43 / 98.23 / 96.17 s (each ≥ its segment; build trims).
Frame intermediates are JPEG (quality 90) instead of the template's
PNG — a render-speed deviation under VM contention; the clips
themselves are standard libx264/yuv420p. Portrait segments and
burned captions are derived by build_umbrella.py at build time
from these landscape clips + panels/beat1–4.ass (pre-generated
here from timings.json).

## CARDS (cover verification, from the rendered cards, 4.6 s frames)
- intro-card.mp4 (474 KB) / intro-card-portrait.mp4 (450 KB),
  outro-card-landscape.mp4 (246 KB) / outro-card-portrait.mp4
  (230 KB), generated by build-tools/make_intro_cards.py +
  make_outro_cards.py at hue 175.8°.
- Landscape card frame READ: "Episode 107" and
  "What is Edge Detection?" seen exactly, Title Case. Saturated-
  pixel circular mean hue 204.6° → implied base 28.8°, consistent
  with the series base (≈25–30°) — hue OK.
- Portrait card frame READ: "What is Edge Detection?" (title
  only, by design), mean hue 205.6° → implied base 29.8° — OK.

## SUBTITLES + TRANSLATED SCRIPTS
make_subtitles.py run: subtitles/edge-detection.{en,es,fr,it,pa,
pt-br,pt-pt,zh}.srt (8 tracks; cues en 105, fr 93, es 87, it 88,
pt-br 87, pt-pt 87, zh 68, pa 77; all ending 00:05:53,133) plus
edge-detection.en.studio.srt. Translated scripts script.{es,fr,
it,pa,pt-br,pt-pt,zh}.md — machine drafts, sentence-aligned
[11,11,9,11] in every language (pt-pt currently identical to
pt-br; native review recommended, as per series practice).

## NON-SYNCING FILES IN THIS FOLDER (bulk Mac push list)
Per the standing sync rules these do NOT propagate through Mac
sync and must be pushed explicitly with byte verification:
intro-card.mp4, intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md,
script.{es,fr,it,pa,pt-br,pt-pt,zh}.md, chapters.md,
subtitles/*.srt (9 files), panels/beat1–4.ass, source.md,
manifest.md, and the adapted pipeline scripts (build.py,
build_umbrella.py, join_umbrella.py, make_clips.py,
make_subtitles.py, make_timings.py, panels.py).

## FLAGS / DEVIATIONS
- No stale placement in the narration: it contains no episode
  numbers; its cross-references (kernel episode = 104, Gaussian
  episode = 105, filtering episodes, "the last filter of this
  section" for Ep108) all match the final 108-episode map.
- Timings generated with whisper "tiny" (see TIMINGS above).
- Clip frame intermediates are JPEG, not PNG (see VISUALS).
- pt-pt subtitle/script text currently identical to pt-br.
- STOPPED before final build/join per the Dec 21, 2026 prep-only
  pipeline change: no out/ finals, nothing collected to files/out/.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 110 (Convolution, Episodes 107–111, in the 125-episode final order). Card verifications and audit references in this file that cite Episodes 104–108 or the 108-episode map are pre-atlas records; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.
