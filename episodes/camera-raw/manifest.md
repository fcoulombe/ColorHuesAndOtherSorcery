# What is Camera RAW? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into `out/`.

Produced Dec 30, 2026 (owner commission: "Keep producing what you
haven't produced"; a first crew died in a daemon restart with only
script.md + source.md written — this run started clean from those two
locked files; narration NOT edited). **Episode 54** in the 172-episode
order, Cameras section, position 3. Card hue: Cameras position 3,
hue scheme v2 nominal 104.5°.

## NARRATION
4 beats, 452 words (118 / 127 / 115 / 92), verified from script.md
before recording. Recorded Dec 30, 2026 on the VM (Rueful Umbrella,
build-tools/umbrella_record.py). Raw takes (audio-umbrella/):
beat1 46.56 s md5 7a00740008f2c98de4fdf1eac9a4e552 ·
beat2 46.92 s md5 8af0a36571395e0cf45c54c7d376df2c ·
beat3 43.20 s md5 4608af4d2d587a5f3aeaed3a6de763a5 ·
beat4 38.68 s md5 f43faafa6869cb04e15cb485b7779351.
Timings: make_timings.py run ON THE MAC with the small ASR model
(~/chaos-whisper-venv, faster-whisper "small", word timestamps) —
timings.json pulled back to this folder. ASR speech ends (fitted):
50.239 / 50.543 / 46.543 / 41.543 s against fitted take lengths
50.609 / 51.000 / 46.957 / 42.043 s, so TAIL_PAD = {1: 0.33, 2: 0.24,
3: 0.29} brings every beat join to a ~0.70 s tail (beat 4 is last).

## VISUALS note
Dec 28, 2026 standards. Beat 1 is a flat 2D pipeline construction on
a dark panel, whole from its first frame: the plate's computed Bayer
mosaic (RGGB, one channel per photosite; a tight crop shown
nearest-neighbour so the photosites read) at left, the JPEG path
(Demosaic → White Balance → Tone Curve → Compress, its copy of the
counts greying out as discarded) and the RAW path (Counts + Metadata
→ Kept) branching right. Every photographic demo is COMPUTED in
numpy/PIL from the episode's plates (plates/foliage.jpg +
plates/facade.jpg, copied from mitchell-filtering with reuse sidecar
notes): Beat 2 quantizes a computed smooth gradient at 256 vs 16,384
levels (banding shown under a ×3 display lift) and renders the
demosaiced plate twice with different per-channel gains (cool/warm)
under the chip "White balance is metadata, not data"; Beat 3 draws
the size bars (no numeric sizes; RAW labelled "Commonly several
times larger") and the development stage (mosaic + RAW container →
developed photograph); Beat 4 inverts the plate as the negative and
fans three computed prints (darker / warmer / cooler) from it, then
resolves to the full finished photograph. Chips/labels are timed to
timings.json sentence anchors; text is white (data colors exempt);
HEADERS == panels.TITLES verified programmatically.

## FINALS (Dec 30, 2026, Mac build, JOIN DONE)
- out/camera-raw-episode-landscape-with-intro-outro.mp4 — 208.50 s,
  8 subtitle tracks, stereo 48 kHz, md5 c4d417c849b021f6d0db5405ceec9edd
  (Mac final, byte-identical in files/out/ and in the staging package).
- out/camera-raw-episode-portrait-native-with-intro-outro.mp4 —
  208.60 s, 8 subtitle tracks, stereo 48 kHz, md5
  8c89e47316b7d391c4461a58daf17d37.
- Exactly one plain cut per orientation in out/ (landscape plain
  191.47 s md5 7f459648c4fe49d68a5780f318a17d40; portrait plain
  191.57 s md5 cc5b66dabe04b7a35d721b78e99df016).
- Segments (built): 50.948 / 51.264 / 47.306 / 42.120 s.
- Cards: nominal hue 104.5° (Cameras position 3, v2); measured on the
  rendered cards: intro 132.1° / outro 132.1° (matched; +27.6° sting
  offset). Title on the card verified from the rendered frame:
  "What is Camera RAW?", no episode number.
- Frame audit done on both finals (beat starts incl. ~0.3/1.5/3.2 s
  into each beat, mid-beats, transitions, close, outro): header pill
  clear of in-scene headlines, no text collisions, Title Case
  headlines, no planning language on screen, no orange text,
  American "color". Subtitle check: first cue at the opening in all
  8 languages, cues in every beat in all 8, EN text matches the
  script; PT-BR and PT-PT genuinely distinct (ficheiro/câmara vs
  arquivo/câmera).
- Staging package: publishing/staging/cameras-section/
  ep54-camera-raw/ (landscape with-intro-outro master md5-verified
  against the Mac final, thumbnail.png = master frame at 6.5 s,
  description.txt with Ep53 ← placeholder chain (no URL — the
  unstaged-neighbour convention) / Ep55 → https://youtu.be/eOuXMDU4I04,
  and all 16 subtitle files: the 8 plain SRTs plus 8 studio SRTs;
  the 7 non-English studio files were derived by the +10.000 s shift
  after proving the method reproduces en.studio.srt byte-for-byte).
- NOT uploaded anywhere; sections.json untouched.
