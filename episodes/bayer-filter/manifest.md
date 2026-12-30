# What is a Bayer Filter? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into `out/`.

Created Dec 30, 2026. **Episode 52** in the 172-episode order, Cameras
section position 1 (opens the produced Cameras block; trio commissioned
Dec 30, 2026: "Keep producing what you haven't produced"). Card hue:
Cameras position 1, hue scheme v2 nominal 189.5°.

## NARRATION
4 beats, **458 narration words** (107 / 131 / 122 / 98), verified from
script.md before recording. Recorded Dec 30, 2026 (Rueful Umbrella,
build-tools/umbrella_record.py). Raw takes: 40.04 / 51.24 / 50.88 /
41.16 s; fitted (atempo 0.92): 43.52 / 55.70 / 55.30 / 44.74 s.
Timings: make_timings.py on the Mac (chaos-whisper-venv, faster-whisper
**small** model, word timestamps) → timings.json.
TAIL_PAD {1: 0.44, 2: 0.29, 3: 0.16} — measured fitted tails
0.26 / 0.41 / 0.54 s padded to a ~0.70 s tail; beat 4 (last) unpadded.
Segments (built): 44.06 / 56.00 / 55.47 / 44.82 s; plain 200.17 s.

## VISUALS
All demonstrations computed in numpy/PIL from real photographic plates
(plates/facade.jpg + plates/foliage.jpg, reused from
mitchell-filtering with sidecar notes). Beat 1: facade plate, computed
photosite grid, magnified brightness-count patch, filter-sheet tint.
Beat 2: flat 2D RGGB tile → full mosaic on a dark panel; proportion
chips; patent chip on the spoken patent sentence. Beat 3: computed
sparse channel fields from the foliage plate (green checkerboard /
red / blue sparse grids), 24 MP arithmetic chip, family row at one
scale (Bayer 2×2, X-Trans 6×6 — pattern verified to hold all three
colors in every row and column, Quad Bayer grouped fours, Foveon
stack). Beat 4: drawn light-budget diagram (absorbed components
dimmed + labelled), closing on the computed grayscale Bayer mosaic
of the foliage plate with a zoomed checkerboard inset.
Frame audit (Dec 30, 2026): two defects found and fixed with
beat-only re-renders — family-row label collisions (labels moved
below the tiles, shortened) and absorbed bars rendering at full
brightness (alpha replaced by a true dim blend).

## FINALS (Dec 30, 2026, Mac build, JOIN DONE)
- out/bayer-filter-episode-landscape-with-intro-outro.mp4 — 217.20 s,
  8 subtitle tracks, stereo 48 kHz, md5 76a65e654b17776892eeb1def8716616
  (Mac final, byte-identical in files/out/ and in the staging package).
- out/bayer-filter-episode-portrait-native-with-intro-outro.mp4 —
  217.23 s, 8 subtitle tracks, md5 856972cb20401e2de69a2eafc45da93b.
- Cards: nominal hue 189.5° (Cameras position 1, v2); measured on the
  rendered cards (saturated-pixel circular mean): intro 215.6° /
  outro 215.7° (matched; +26.1° sting offset). Title only, no episode
  number — verified from the rendered card frame.
- Subtitles: 8 languages, first cue at 0.0 s in all 8, EN text matches
  script.md; cue counts en 59 / fr 57 / es 49 / it 51 / pt-br 50 /
  pt-pt 53 / zh 40 / pa 46. PT-BR and PT-PT are genuinely distinct
  tables. Studio SRTs for all 8 languages derived by the +10.000 s
  shift — proven to reproduce make_subtitles' en.studio.srt
  byte-for-byte before deriving the other seven.
- Chapters in chapters.md.
- Staging package: publishing/staging/cameras-section/
  ep52-bayer-filter/ (landscape master, thumbnail at 6.5 s,
  description with Ep51 ← Zoom Lens chain and Ep53 → Demosaicing
  named without a URL — unstaged-neighbour convention — and all
  16 subtitle files).
- NOT uploaded anywhere; sections.json untouched.
