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

## A — READY for build_all (67)

All inputs verified present on the VM (beat clips ffprobe-validated) and
every non-syncing file pushed to the Mac byte-verified
(bytes_written == VM size). Push status: complete for all 28.

| Ep | Slug | Title |
|----|------|-------|
| 52 | video-codec-fundamentals | What is Video Codec Fundamentals? |
| 53 | h264 | What is H.264? |
| 54 | h265 | What is H.265? |
| 55 | vp9-and-family | What is VP9 and Family? |
| 56 | av1 | What is AV1? |
| 60 | crt | What is CRT? |
| 61 | lcd-mini-led | What is LCD and Mini LED? |
| 62 | qled | What is QLED? |
| 63 | oled | What is OLED? |
| 64 | plasma | What is Plasma? |
| 65 | microled | What is MicroLED? |
| 66 | display-calibration | What is Display Calibration? |
| 68 | dlp | What is DLP? |
| 69 | 3lcd | What is 3LCD? |
| 70 | lcos | What is LCoS? |
| 72 | reflection | What is Reflection? |
| 73 | refraction | What is Refraction? |
| 74 | diffraction | What is Diffraction? |
| 75 | interference | What is Interference? |
| 76 | polarization | What is Polarization? |
| 77 | scattering | What is Scattering? |
| 78 | absorption | What is Absorption? |
| 79 | rainbow | What is a Rainbow? |
| 91 | exposure | What is Exposure? |
| 92 | shutter-speed | What is Shutter Speed? |
| 94 | iso | What is ISO? |
| 95 | contrast | What is Contrast? |
| 96 | white-balance | What is White Balance? |
| 23 | painters-algorithm | What is Painter's Algorithm? |
| 24 | porter-duff | What is Porter-Duff? |
| 25 | premultiplied-alpha | What is Premultiplied Alpha? |
| 26 | additive-blend-modes | What is Additive Blending? | ← RETITLED + REFOCUSED Dec 23, 2026 (was "What is Additive and Blend Modes?"): all 4 beats re-recorded, new two-lamp opening, 654 words, plain 270.43 s → expect final ≈287.4 s. REBUILT Dec 23, 2026 evening — new Mac final 287.47 s (see the EVENING BUILD annotation in Counts). |
| 27 | linear-vs-gamma-blending | What is Linear vs Gamma Blending? |
| 28 | opencolorio | What is OpenColorIO? |
| 29 | aces | What is ACES? |
| 30 | davinci-resolve-color | What is Color in DaVinci Resolve? |
| 31 | blender-color | What is Color in Blender? |
| 32 | unreal-engine-color | What is Color in Unreal Engine? |
| 33 | icc-profiles | What are ICC Profiles? |
| 97 | point-sampling | What is Point Sampling? |
| 102 | aliasing | What is Aliasing? |
| 103 | supersampling | What is Supersampling? |
| 104 | msaa | What is MSAA? |
| 106 | fxaa | What is FXAA? |
| 107 | taa | What is TAA? |
| 108 | convolution-kernel | What is a Convolution Kernel? |
| 109 | gaussian-blur | What is Gaussian Blur? |
| 110 | sharpening | What is Sharpening? |
| 111 | edge-detection | What is Edge Detection? |
| 112 | bilateral-filter | What is a Bilateral Filter? |

Notes:
- Episodes 72–76, 91, 92, 95, 96 also appear in list B — they already have
  VM finals; a Mac build simply makes the canonical masters (done Dec 21,
  2026 for the original 11). Ep94 and Ep110 had no complete VM final.
- Ep77/Ep79 timings.json are word-share ESTIMATES (ASR was OOM-killed 3×;
  documented in their manifests) — accepted state.
- Ep28 opencolorio: the 13:15 "ambiguous" flag is CLEARED — clips
  re-verified complete (90.07 / 100.80 / 69.17 / 79.50 s).
- Ep31 blender-color beat 1: the "two episodes ago" line was FIXED
  Dec 22, 2026 (whole-beat re-record to "three episodes ago") as part
  of the 24-line xref fix pass — all 24 approved lines + the two
  "Episode Ninety-Three" atlas retargets are complete, re-recorded,
  re-timed, re-subtitled in all tracks and pushed byte-verified.
- Ep27 linear-vs-gamma-blending: verified render-ready by its section
  agent; its 21 non-syncing files (timings, scripts, subtitles, chapters,
  manifest, source) were pushed byte-verified by the babysit watch on
  Dec 21, 2026. Cards NOT pushed — the Mac card run owns them.
- Optics Ep82 concave-lens · Ep83 focal-length · Ep84 lens-aberration ·
  Ep85 lens-coating · Ep86 aspheric-lens · Ep87 zoom-lens: prep
  complete Dec 22, 2026 (24/24 clips strict-audited within 0.1 s of
  the current timings — the xref re-recorded beats match their new
  takes); 126 non-syncing files pushed byte-verified Dec 22, 2026.
  Timings are faster-whisper TINY (labelled in each timings.json).
- Ep81 convex-lens: prep complete Dec 22, 2026 after the approved
  refraction-line fix (see list C note); real small-model timings,
  clips 61.97 / 87.83 / 83.37 / 69.90 s, plain total 302.7 s;
  21 non-card files pushed byte-verified. Optics 80–87 fully prepped.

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

## C — NOT READY (10)

State as of Dec 21, 2026 ~18:40 EST (fleet audit). A serial retry driver
(/tmp/retry_driver.py → /tmp/retry_driver2.py, log /tmp/retry_driver.log)
is working through the "retry driver" groups below, one step at a time
with thread caps; renders are slow because the whole fleet shares
1.5 CPUs. Episodes owned by live section agents are marked as such.

### Retry driver queue — clips only, timings + subtitles in place (2)

Ep40 measurement, Ep41 psnr, Ep42 delta-e and Ep43 metamerism DONE
Dec 22, 2026 (clips rendered by the retry driver, synced to the
Mac) — moved to list A.

| Ep | Slug | Missing |
|----|------|---------|
| 44 | gamut-coverage | DONE Dec 23, 2026 — clips rendered by the retry driver and synced; moved to A |
| 109 | gaussian-blur | DONE Dec 23, 2026 — the beat-4 broadcasting bug was fixed in make_clips.py (line 597: dropped `edges[..., None]`; FIND_EDGES on the RGB plate already returns a 3-channel array) and beat4.mp4 rendered on the VM (86.90 s, decode clean, frames spot-checked) and pushed to the Mac byte-verified; moved to A |

### Retry driver queue — subtitles + clips (3)

| Ep | Slug | Missing |
|----|------|---------|
| 93 | f-number | subtitles, clips/beat1–4.mp4 |
| 97 | point-sampling | DONE Dec 23, 2026 — subtitles generated and clips rendered by the retry driver and synced; timings + 9 subtitles + script.md pushed byte-verified; moved to A |
| 99 | mipmapping | subtitles, clips/beat1–4.mp4 |

### Retry driver queue — timings (ASR) + subtitles + clips (3)

Ep98 bilinear-filtering · Ep100 trilinear-filtering ·
Ep101 anisotropic-filtering

Image Codecs Ep45–48 MOVED TO LIST A Dec 22, 2026: François's Mac
make_clips loop finished all four episodes overnight (verified on the
Mac Dec 22, 2026: image-codec-fundamentals, tga-jpeg-png,
hardware-image-codecs and bc7 each hold all 4 beat clips). The clips
exist ONLY on the Mac — build_all for these four runs from the Mac
folders; the VM folders intentionally have no beat clips.

Video Codecs Ep52–56 MOVED TO LIST A Dec 22, 2026: finisher verified
all five render-ready (narration, timings, clips landscape+portrait,
subtitles ×9, chapters, manifests) and pushed every non-syncing file
byte-verified (cards excluded). Its flag that VP9 beat 3 calls AV1
"the next episode" wrongly did NOT check out: sections.json has
VP9 55 → AV1 56, and neither script contains the flagged lines.

### Retry driver queue — record narration + timings + subtitles + clips (0)

(Empty — the group's only episode, Ep81 convex-lens, completed
Dec 22, 2026 and moved to list A.)

### With live section agents — not stalled, not in the retry queue (18)

- Screens: MOVED TO LIST A Dec 22, 2026 — all 7 (Ep60 crt · Ep61
  lcd-mini-led · Ep62 qled · Ep63 oled · Ep64 plasma · Ep65 microled ·
  Ep66 display-calibration) prep complete; 20 non-card files each pushed
  byte-verified. The xref fixes LANDED in qled (beats 2+4), oled
  (beats 1+3) and plasma (beat 2): affected clips re-rendered post-fix
  and qled fully re-pushed, so the Mac holds only post-fix files.
  Timings are base-model ASR (documented). Ep66's beat-4 close
  ("Next, the light itself…") still awaits François's re-point vs
  lookahead ruling — narration untouched.
- Projectors deep-dives: MOVED TO LIST A Dec 22, 2026 — Ep68 dlp ·
  Ep69 3lcd · Ep70 lcos prep complete; stale pre-renumber metadata
  (script headers, chapter titles, manifests) corrected to 68/69/70 and
  63 non-card files pushed byte-verified Dec 22, 2026 (cards excluded —
  the Mac card run owns them). Timings are base-model ASR (small was
  OOM-killed; documented in each timings.json/manifest).
- Ep81 convex-lens: MOVED TO LIST A Dec 22, 2026 — the beat-2
  refraction line was FIXED on François's "Fix it" ("got an episode
  of its own earlier in this series"; Refraction is Ep73), the
  full-episode audit found no other false line, and the episode was
  completed end-to-end (record, small-model timings, clips audited,
  subtitles, chapters; 21 non-card files pushed byte-verified).
  Optics and Lenses (80–87) is now fully prepped.
- Alpha: Ep22 alpha — MOVED TO LIST A (verified Dec 22, 2026: the
  older "beats 3–4 HELD" note was stale; the folder holds all 4 beat
  clips, full 4-beat timings, 9 subtitle files, and its manifest
  states PREP COMPLETE — the Twenty-Four / Twenty-Five fix landed
  Dec 21, 2026 and 25 files were pushed byte-verified).
- Anti-Aliasing (section agent, post-ruling): Ep103
  supersampling · Ep104 msaa · Ep106 taa — were held for a
  stale-number ruling; François ruled Dec 21, 2026; after the
  atlas shift the lines were retargeted to "Episode One
  Hundred Two" (Dec 21, 2026, 22:03 EST). ALL THREE COMPLETE
  with the retarget (flagged beats re-recorded, ASR-verified
  "episode 102", clips decode-verified, files pushed
  byte-verified) — in list A.
- Absorption: Ep78 absorption — PREP COMPLETE Dec 21, 2026 ~23:01 EST (real ASR timings via base fallback, clips decode-verified, 20 non-card files pushed byte-verified; in the ready table above). OPEN: beat-4 Paint line is recorded as a forward reference ("You will meet this law again, in a paint can…") but Paint (Ep34–39) now precedes it — backward-reference re-record awaits François's ruling; logged in absorption/manifest.md.
  (François approved the corrected beat-4 lines Dec 21, 2026).

### Paint — timings owned by the Paint ASR retry driver (5)

Ep35 cmyk · Ep36 ink-vs-paint · Ep37 yellow-vs-green · Ep38 ryb ·
Ep39 kubelka-munk — timings.json still blocked on ASR under memory
contention (the paint-prep retry driver keeps retrying; caches were
0/20 beats at its last report). Clips cannot render until timings land.
All other Paint inputs (scripts, narration ×4 each, plates, cards,
subtitle scripts) are in place.

### Convolution remainder (0)

RESOLVED Dec 22, 2026: the whole Convolution section is in list A
except Ep108 gaussian-blur (clips only, in the retry queue above) —
and Ep108 joined list A Dec 23, 2026 (beat-4 bug fixed and clip
rendered, see the clips-only queue above), so the section is
complete in A.
The section coordinator's report used pre-atlas numbers (104–108);
stale metadata in script.md headers, manifests and EP_LABELs was
corrected to 107–111 and 103 non-card files pushed byte-verified.
convolution-kernel and sharpening have no chapters.md (not a build
input). Ep111 bilateral-filter's recorded close ("That is the end
of Color, Hues, And Other Sorcery") now ends the core series only —
framing is François's open ruling; narration untouched.

## Counts

- A — Ready: 67 (11 built on the Mac Dec 21, 2026 + 56 pushed since)
- CARD REBUILD DONE Dec 22, 2026: François ran the 28-episode Mac
  rebuild (display-fundamentals, screens, projectors, light-perception,
  optics-lenses, paint, rgbm, openexr, bc6h, h273-cicp, reflection,
  refraction, diffraction, interference, polarization, exposure,
  shutter-speed, iso, contrast, white-balance, scattering, rainbow,
  opencolorio, aces, davinci-resolve-color, blender-color,
  unreal-engine-color, icc-profiles) — build-log.txt SUMMARY: all 28
  OK, every join audio/video check passed, durations match the
  canonical masters. All 28 now carry final-number cards.
- ALPHA SECTION BUILT Dec 22, 2026: François ran the 6-episode Mac
  build (alpha, painters-algorithm, porter-duff, premultiplied-alpha,
  additive-blend-modes, linear-vs-gamma-blending) — build-log.txt
  SUMMARY (709 s): all 6 OK. Verified from the log: every JOIN DONE
  present, all four cuts per episode joined with audio/video OK and
  8 subtitle tracks embedded. Landscape-with-intro-outro finals:
  alpha 341.93 s, painters-algorithm 349.83 s, porter-duff 347.43 s,
  premultiplied-alpha 367.60 s, additive-blend-modes 354.10 s,
  linear-vs-gamma-blending 370.70 s — each within 0.06 s of its
  manifest plain total + 17 s (intro + outro). These six were built
  for the first time with final-number cards; no rebuild needed.
- POINT-SAMPLING + GAUSSIAN-BLUR BUILT Dec 23, 2026: François ran the
  2-episode Mac build — SUMMARY (275 s): both OK, verified from the
  log (all joins OK, 8 subtitle tracks each). Finals:
  point-sampling 367.47 s, gaussian-blur 360.73 s. Point-sampling's
  first attempt that day had failed on a wrong make_subtitles.py
  sitting in its Mac folder (Reflection's file — fixed and audited
  across all episodes, Dec 23, 2026).
- ALPHA-TO-COVERAGE RENUMBER Dec 23, 2026: "What is
  Alpha-to-Coverage?" (alpha-to-coverage) inserted in
  Anti-Aliasing at Ep105, after MSAA (owner ruling, Color chat,
  Dec 23, 2026, 17:07 EST; SETUP ONLY — the new episode is NOT
  in this ready list and has no production inputs). FXAA (106),
  TAA (107) and all five Convolution episodes (108–112) shift
  +1. EP_LABELs updated in the seven movers' build_umbrella.py
  (VM and Mac verified byte-identical), intro/outro cards
  regenerated on the VM from the updated sections.json,
  verified from the rendered frames (new number, exact title,
  golden-angle hue for the new number), and all 28 card files
  pushed to the Mac byte-verified. NOTE: gaussian-blur's Mac
  final, built earlier the same day (360.73 s), still carries
  its OLD Ep108 intro card — it needs a rebuild on the Mac
  against the new Ep109 card now in its folder. Series total:
  146 episodes, 19 sections. Xref audit:
  doc-review/a2c-shift-xref-audit-2026-12-23.md.
- BLEND MODES ATLAS APPEND Dec 23, 2026: five entries appended
  at the end of the Blend Modes atlas — multiply (147),
  screen (148), overlay (149), soft-light (150), hard-light
  (151) — the five modes formerly surveyed in Ep26, moved here
  by Ep26's owner-approved refocus (Option 1; SETUP ONLY).
  The five are atlas STUBS: not in this ready list, no
  production inputs, nothing to build. Nothing renumbered.
  Series total: 151 episodes, 19 sections.
- EVENING BUILD Dec 23, 2026: François ran the 11-episode Mac
  build (alpha, painters-algorithm, porter-duff,
  premultiplied-alpha, additive-blend-modes,
  linear-vs-gamma-blending, gaussian-blur, mipmapping,
  f-number, bilinear-filtering, trilinear-filtering) —
  build-log.txt SUMMARY: all 11 OK. Verified finals
  (landscape-with-intro-outro): alpha 237.23 s,
  painters-algorithm 375.80 s, porter-duff 351.03 s,
  premultiplied-alpha 382.73 s, additive-blend-modes
  287.47 s (the retitled/refocused cut, new title "What is
  Additive Blending?"), linear-vs-gamma-blending 400.53 s,
  gaussian-blur 360.73 s (rebuilt against its new Ep109
  card, resolving the stale-card note above), mipmapping
  353.03 s, f-number 351.53 s, bilinear-filtering 356.80 s,
  trilinear-filtering 359.23 s. The six Alpha staging
  packages were refreshed with these finals and verified
  Dec 23, 2026 (8 subtitle streams each, chapters and EN
  cue counts checked against production) — READY FOR
  REPLACEMENT UPLOAD.
- NEWLY BUILD-READY Dec 23, 2026 (retry-driver queue
  COMPLETE): anisotropic-filtering (clips finished) and
  the four Paint timings episodes — cmyk, ink-vs-paint,
  yellow-vs-green, kubelka-munk — are now build-ready and
  join list A for the next Mac build run. (The driver's
  one "failed" entry, gaussian-blur/clips, is the stale
  bookkeeping of the line-597 bug fixed separately Dec 23,
  2026; the episode was built successfully — see above.)
- B — VM-built: 9 (all 9 are also in A)
- C — Not ready: 10 (1 + 3 + 3 + 0 = 7 in the retry-driver queue —
  Measurement, PSNR, Delta E and Metamerism clips all completed
  Dec 22, 2026 (19:19–20:10 EST) and moved to A; Gamut Coverage
  clips completed Dec 23, 2026 ~03:41 EST and moved to A; Point
  Sampling subtitles + clips completed Dec 23, 2026 and moved to A;
  Gaussian Blur completed Dec 23, 2026 — beats 1–3 rendered by the
  driver, beat 4 unblocked by the make_clips.py line-597 fix,
  rendered on the VM and pushed byte-verified; moved to A;
  0 with a live section agent — the Light/Cameras batch completed
  Dec 22, 2026 with all 11 VM finals built (Ep72–76, 91–96);
  5 Paint timings; 0 Convolution remainder)
- Queue total checked: 77 episodes (per build-tools/sections.json,
  excluding the already produced/published set)
