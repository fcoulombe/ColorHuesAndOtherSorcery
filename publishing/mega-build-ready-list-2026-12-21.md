# Mega Build Ready List — Dec 21, 2026

**Renumbered Dec 21, 2026 (COLOR-FIRST PASS):** episode numbers updated to the color-first order (Alpha Compositing 22–27 … Cameras 88–93); every slug's readiness state is unchanged from the pre-pass list.

**Renumbered Dec 21, 2026 (CAMERA TRIO + ATLAS PASS):** the camera trio (bayer-filter 88, demosaicing 89, camera-raw 90 — setup-only stubs, not in any build queue) pushes Cameras' six to Ep91–96 and everything after +3 (Filtering 97–101, Anti-Aliasing 102–106, Convolution 107–111); the new Color Spaces and Models atlas (Ep112–125) is stubs only. Every slug's readiness state below is unchanged — numbers only.

Consolidation pass, Dec 21, 2026 ~13:20 EST; updated by the failure-audit /
retry pass, Dec 21, 2026 ~18:40 EST. Readiness verified against what
`build_all.py` actually consumes per episode folder (build_umbrella.py +
make_subtitles.py + join_umbrella.py):

- `script.md`, `panels.py`, `build_umbrella.py`, `make_subtitles.py`,
  `join_umbrella.py` present
- `audio-umbrella/beat1..4.mp3` (all 4 narration takes)
- `clips/beat1..4.mp4` (all 4 beat clips, pre-rendered — build_all does NOT
  run make_clips.py; the folder build.py chain does, build_all doesn't)
- `intro-card.mp4`, `intro-card-portrait.mp4`, `outro-card-landscape.mp4`,
  `outro-card-portrait.mp4` (join_umbrella consumes the pre-made cards)

Notes on what is NOT a build_all input: `timings.json` is optional for the
build itself (panels.py falls back to word-share timing; it is only required
by make_clips.py when rendering beat clips, and by the caption-accuracy pass)
— but where it exists it was pushed to the Mac anyway, along with script.md,
chapters.md, manifest.md, all subtitles/*.srt (incl. *.studio.srt) and the
translated script.<lang>.md files, none of which the 10-minute sync carries.

Build command (project root, on the Mac) — the 14 episodes added Dec 21
evening (the original 11 were already built Dec 21, 2026, all OK):

```
python3 clean_all.py scattering rainbow painters-algorithm porter-duff premultiplied-alpha additive-blend-modes linear-vs-gamma-blending opencolorio aces davinci-resolve-color blender-color unreal-engine-color icc-profiles aliasing fxaa 2>&1 | tee build-log.txt
PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py scattering rainbow painters-algorithm porter-duff premultiplied-alpha additive-blend-modes linear-vs-gamma-blending opencolorio aces davinci-resolve-color blender-color unreal-engine-color icc-profiles aliasing fxaa 2>&1 | tee -a build-log.txt
```

## A — READY for build_all (26)

All inputs verified present on the VM (beat clips ffprobe-validated) and
every non-syncing file pushed to the Mac byte-verified
(bytes_written == VM size). Push status: complete for all 26.

| Ep | Slug | Title |
|----|------|-------|
| 72 | reflection | What is Reflection? |
| 73 | refraction | What is Refraction? |
| 74 | diffraction | What is Diffraction? |
| 75 | interference | What is Interference? |
| 76 | polarization | What is Polarization? |
| 77 | scattering | What is Scattering? |
| 79 | rainbow | What is a Rainbow? |
| 91 | exposure | What is Exposure? |
| 92 | shutter-speed | What is Shutter Speed? |
| 94 | iso | What is ISO? |
| 95 | contrast | What is Contrast? |
| 96 | white-balance | What is White Balance? |
| 23 | painters-algorithm | What is Painter's Algorithm? |
| 24 | porter-duff | What is Porter-Duff? |
| 25 | premultiplied-alpha | What is Premultiplied Alpha? |
| 26 | additive-blend-modes | What is Additive and Blend Modes? |
| 27 | linear-vs-gamma-blending | What is Linear vs Gamma Blending? |
| 28 | opencolorio | What is OpenColorIO? |
| 29 | aces | What is ACES? |
| 30 | davinci-resolve-color | What is Color in DaVinci Resolve? |
| 31 | blender-color | What is Color in Blender? |
| 32 | unreal-engine-color | What is Color in Unreal Engine? |
| 33 | icc-profiles | What are ICC Profiles? |
| 102 | aliasing | What is Aliasing? |
| 105 | fxaa | What is FXAA? |
| 110 | edge-detection | What is Edge Detection? |

Notes:
- Episodes 72–76, 91, 92, 95, 96 also appear in list B — they already have
  VM finals; a Mac build simply makes the canonical masters (done Dec 21,
  2026 for the original 11). Ep94 and Ep110 had no complete VM final.
- Ep77/Ep79 timings.json are word-share ESTIMATES (ASR was OOM-killed 3×;
  documented in their manifests) — accepted state.
- Ep28 opencolorio: the 13:15 "ambiguous" flag is CLEARED — clips
  re-verified complete (90.07 / 100.80 / 69.17 / 79.50 s).
- Ep31 blender-color beat 1 says OCIO is "two episodes ago" (actually
  three) — known narration flag, François's call; pushed as-is.
- Ep27 linear-vs-gamma-blending: verified render-ready by its section
  agent; its 21 non-syncing files (timings, scripts, subtitles, chapters,
  manifest, source) were pushed byte-verified by the babysit watch on
  Dec 21, 2026. Cards NOT pushed — the Mac card run owns them.

## B — VM-BUILT (finals already exist, 9)

Complete landscape + portrait with-intro-outro finals produced on the VM by
the Light/Cameras batch. Collected in files/out/: reflection, refraction,
shutter-speed, contrast, white-balance. Present in the episode's own out/
only: diffraction, interference, polarization, exposure.

| Ep | Slug |
|----|------|
| 72 | reflection |
| 73 | refraction |
| 74 | diffraction |
| 75 | interference |
| 76 | polarization |
| 91 | exposure |
| 92 | shutter-speed |
| 95 | contrast |
| 96 | white-balance |

Partial: Ep94 iso has a VM landscape with-intro-outro final only (portrait
final is the plain cut) — it is in list A for a full Mac build (built
Dec 21, 2026).

## C — NOT READY (51)

State as of Dec 21, 2026 ~18:40 EST (fleet audit). A serial retry driver
(/tmp/retry_driver.py → /tmp/retry_driver2.py, log /tmp/retry_driver.log)
is working through the "retry driver" groups below, one step at a time
with thread caps; renders are slow because the whole fleet shares
1.5 CPUs. Episodes owned by live section agents are marked as such.

### Retry driver queue — clips only, timings + subtitles in place (7)

| Ep | Slug | Missing |
|----|------|---------|
| 40 | measurement | clips/beat1–4.mp4 (rendering now) |
| 41 | psnr | clips/beat1–4.mp4 |
| 42 | delta-e | clips/beat1–4.mp4 |
| 43 | metamerism | clips/beat1–4.mp4 |
| 44 | gamut-coverage | clips/beat1–4.mp4 |
| 108 | gaussian-blur | clips/beat1–4.mp4 |
| 109 | sharpening | clips/beat4.mp4 |

### Retry driver queue — subtitles + clips (4)

| Ep | Slug | Missing |
|----|------|---------|
| 93 | f-number | subtitles, clips/beat1–4.mp4 |
| 52 | video-codec-fundamentals | subtitles, clips/beat1–4.mp4 |
| 97 | point-sampling | subtitles, clips/beat1–4.mp4 |
| 99 | mipmapping | subtitles, clips/beat1–4.mp4 |

### Retry driver queue — timings (ASR) + subtitles + clips (12)

Ep45 image-codec-fundamentals (timings done since 13:20; subtitles + clips
queued) · Ep46 tga-jpeg-png · Ep47 hardware-image-codecs · Ep48 bc7 ·
Ep53 h264 · Ep54 h265 · Ep55 vp9-and-family · Ep56 av1 ·
Ep98 bilinear-filtering · Ep100 trilinear-filtering ·
Ep101 anisotropic-filtering · Ep107 convolution-kernel

### Retry driver queue — record narration + timings + subtitles + clips (1)

| Ep | Slug | Missing |
|----|------|---------|
| 81 | convex-lens | audio-umbrella/beat1–4.mp3 (no takes recorded), timings.json, subtitles, clips/beat1–4.mp4 |

### With live section agents — not stalled, not in the retry queue (21)

- Screens (Screens chain, relaunched after the Dec 21 runtime restart):
  Ep60 crt (timings + subtitles done; clips rendering) · Ep61 lcd-mini-led
  (timings + subtitles done; clips rendering) · Ep62 qled · Ep63 oled ·
  Ep64 plasma · Ep65 microled · Ep66 display-calibration
  (timings/subtitles/clips queued in the chain)
- Projectors (render_rest.sh driver): Ep68 dlp (beat1 done; beats 2–4
  rendering) · Ep69 3lcd · Ep70 lcos
- Optics (render workers relaunched): Ep82 concave-lens · Ep83
  focal-length · Ep84 lens-aberration · Ep85 lens-coating · Ep86
  aspheric-lens · Ep87 zoom-lens (all timings + subtitles done; clips
  rendering serially)
- Alpha: Ep22 alpha — beats 3–4 narration deliberately HELD (its
  timings.json is partial by design, "held pending owner ruling"); beats
  1–2 clips exist. NOT a failure.
- Anti-Aliasing remainder (section agent, post-ruling): Ep103
  supersampling · Ep104 msaa · Ep106 taa — were held for a stale-number
  ruling; François ruled Dec 21, 2026 and the section agent is prepping
  them now.
- Absorption: Ep78 absorption — dedicated production agent prepping it
  (François approved the corrected beat-4 lines Dec 21, 2026).

### Paint — timings owned by the Paint ASR retry driver (5)

Ep35 cmyk · Ep36 ink-vs-paint · Ep37 yellow-vs-green · Ep38 ryb ·
Ep39 kubelka-munk — timings.json still blocked on ASR under memory
contention (the paint-prep retry driver keeps retrying; caches were
0/20 beats at its last report). Clips cannot render until timings land.
All other Paint inputs (scripts, narration ×4 each, plates, cards,
subtitle scripts) are in place.

### Convolution remainder (1)

Ep111 bilateral-filter — clips/beat3–4 rendering by its own driver
(bf_clips34.py); beats 1–2 done, timings + subtitles in place.

## Counts

- A — Ready: 26 (11 built on the Mac Dec 21, 2026 + 15 pushed since)
- B — VM-built: 9 (all 9 are also in A)
- C — Not ready: 51 (7 + 4 + 12 + 1 = 24 in the retry-driver queue;
  21 with live section agents, incl. Ep78/Ep22/Ep103/Ep104/Ep106;
  5 Paint timings; 1 Convolution remainder)
- Queue total checked: 77 episodes (per build-tools/sections.json,
  excluding the already produced/published set)
