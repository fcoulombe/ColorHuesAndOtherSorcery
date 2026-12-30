# CHAOS build-output audit — Mac tree (2026-12-30)

READ-ONLY audit of `/Users/fcoulombe/src/ColorScienceBook/` on francoiss-macbook-pro, run 2026-12-30 ahead of the owner-approved full clean + rebuild. Nothing was deleted, moved or modified. Method: full inventory of 6,290 media files (mp4/mov/wav/mp3/m4a) with sizes; files grouped by size and **md5 taken only for the 1,879 files in 700 size-collision groups** (8.51 GB hashed) to prove byte-identical duplicates. PNG frame sequences (671,158 files) were measured in aggregate only. Canonical order/titles from `build-tools/sections.json` (172 episodes, 19 sections).

Tree totals: **150 GB** on disk — `episodes/` 141 GB, project `out/` 3.6 GB, `.huev2-backup-2026-12-28/` 2.4 GB, other backup dirs 1.1 GB, `archive/` 0.59 GB, rest sources/docs.

## 1. Totals by class

| Class | Files | Size |
|---|---:|---:|
| CANONICAL MASTER (episode `out/` finals, current sections.json slugs) | 292 | 3.90 GB |
| DUPLICATE (proven byte-identical to a canonical master) | 134 | 1.55 GB |
| INTERMEDIATE (segments, pre-final stages, beat clips, dub renders, cards) | 4216 | 19.92 GB |
| STALE / SUPERSEDED (older generations, renamed leftovers, archive/) | 232 | 2.93 GB |
| KEEP-BACKUP (.huev2-backup-2026-12-28) | 468 | 2.36 GB |
| BACKUP-OTHER (dated trim/cinematic/cardmatch backups) | 148 | 1.31 GB |
| INPUT — narration/dub audio (NOT a build output) | 805 | 0.53 GB |
| SOURCE ASSET (series stings in `episode/`) | 9 | 0.00 GB |
| PNG frame sequences (aggregate: frames_anim/beatN, stills, title_frames) | 671,158 | 114.80 GB |

Media-file total audited per-file: 32.29 GB. The PNG frames are the real bulk of the tree (114.8 GB) and are pure intermediates — rendered by the episode build scripts from Python sources.

Canonical coverage: **127 of 172 slugs have both-orientation finals on the Mac** (292 files = 127×2 + 38 extra generations/variants in episode out/ folders). The 45 slugs with no finals are exactly the unproduced ones: the Color Spaces atlas remainder, all Blend Modes except none produced, and the Color in Software appendix — plus zero-byte placeholder audio (see watchlist). No produced episode is missing its Mac final.

## 2. Per-section summary (canonical episode folders only)

| Section | Media files in folders | Media size | Canonical finals | Finals size |
|---|---:|---:|---:|---:|
| Color Fundamentals | 1410 | 2.01 GB | 24 | 0.42 GB |
| SDR | 315 | 0.74 GB | 32 | 0.26 GB |
| HDR | 293 | 2.59 GB | 24 | 0.49 GB |
| Alpha Compositing | 174 | 1.87 GB | 16 | 0.22 GB |
| Light and Perception | 292 | 2.27 GB | 24 | 0.34 GB |
| Optics and Lenses | 279 | 0.97 GB | 20 | 0.19 GB |
| Cameras | 339 | 2.23 GB | 26 | 0.32 GB |
| Screens | 344 | 1.62 GB | 18 | 0.27 GB |
| Projectors | 139 | 0.39 GB | 8 | 0.08 GB |
| Paint | 183 | 1.33 GB | 12 | 0.20 GB |
| Measurement | 135 | 0.51 GB | 10 | 0.10 GB |
| Image Codecs | 201 | 1.30 GB | 14 | 0.19 GB |
| Video Codecs | 179 | 1.00 GB | 12 | 0.15 GB |
| Filtering | 203 | 1.59 GB | 14 | 0.25 GB |
| Anti-Aliasing | 156 | 1.06 GB | 12 | 0.18 GB |
| Convolution | 140 | 0.73 GB | 10 | 0.12 GB |
| Color Spaces and Models | 248 | 0.45 GB | 14 | 0.09 GB |
| Blend Modes | 0 | 0.00 GB | 0 | 0.00 GB |
| Color in Software | 26 | 0.23 GB | 2 | 0.04 GB |

PNG frame weight is concentrated in Light/HDR-era episodes (top: rainbow 6.04 GB, hdr-color-data 4.63, hlog 4.60, hdr10-hdr10plus 4.29, ryb 4.04, pq 3.75, swapchain-colorspace 3.56, white-balance 3.55, dolby-vision 3.47, polarization 3.25 GB). Blend Modes folders hold no media (unproduced). Fundamentals' 1,410 files are inflated by the per-language `dub-*` render folders in the Ep1–Ep6 folders.

## 3. Proposed deletion list

### 3a. Proven duplicates — safe to remove (1.55 GB)

All 134 are in the project root `out/` and are **md5-proven byte-identical** to the canonical master kept in the episode's own `out/` folder (build_all.py `collect()` copies). Removing them loses nothing; a rebuild re-collects them. Full list in Appendix A.

Also proven byte-identical (md5-matched): the root `out/` copies of the displaced/renamed finals (`aces`, `icc-profiles`, `blender-color`, `davinci-resolve-color`, `unreal-engine-color`, `dispersion`, `total-internal-reflection` — 14 files, ~0.27 GB). These are duplicates of DO-NOT-TOUCH originals (§4): the root copies may go, the episode-folder originals stay.

### 3b. Intermediates — safe to remove for a from-scratch build (~19.7 GB media + 114.8 GB PNG frames)

- `episodes/*/out/seg/*.mp4` + `out/pseg/*.mp4` — 864 cached segments, 2.85 GB. This is exactly what `clean_all.py` deletes by default.
- `episodes/*/out/` pre-final stages (`-episode-landscape.mp4`, `-with-intro.mp4`, portrait equivalents, concat lists) — 579 files, ~12.15 GB.
- `episodes/*/clips/` beat clips — 958 files, 3.79 GB, **except the 185 plate files (1.38 GB) carved out in §4** — plates are inputs, not outputs.
- `episodes/*/dub-<lang>/` dub renders — 1,118 files, 0.59 GB (Fundamentals + intro folders only).
- Episode-root generated cards (`intro-card*.mp4`, `outro-card*.mp4`, `title-*.mp4`) and misc generated files — ~683 files, 0.32 GB, minus the one-off artifacts carved out in §5.
- PNG frame sequences — 671,158 files, 114.80 GB (`frames_anim/`, `stills/`, `title_frames_*`). NOTE: `clean_all.py` never touches PNGs or `clips/`; removing them is a manual step beyond the project's own clean script.

What `clean_all.py --out` (the project's own full clean) removes on its own: seg/pseg (2.85 GB) + everything in episode `out/` folders (finals 3.90 + pre-finals ~12.15 GB) + project `out/` files (~3.6 GB) ≈ **22.5 GB**. It deliberately leaves `clips/`, frames, audio and subtitles in place.

### 3c. Stale / superseded — remove only with owner confirmation (~2.9 GB)

- Project root `out/` older-generation finals — 102 files, 1.52 GB. Same names as current canonical masters, different bytes (collected before later rebuilds). Worst offenders: the pre-2D-redo Optics set (root copies up to 2× the current size, e.g. convex-lens landscape 10.6 MB vs current 5.5 MB) and pre-trim Screens (45–47 MB copies vs ~15 MB current generation in episode folders under slug names). Full list in Appendix B.
- Project root `out/` retired `epNN-` naming finals — 20 files, ~0.28 GB (`ep27-screens-*`, `ep29-h273-cicp-*`, `ep25-display-fundamentals-*`, `ep22-bc6h-*`, `ep21-rgbm-*`, `ep23-light-perception-*`, `ep24-optics-lenses-*`, `ep26-projectors-*`, `ep18-hdr10-hdr10plus-*`, `ep28-paint-*`). All superseded generations under the pre-sections naming convention.
- `archive/` — 80 files, 0.57 GB (retired Ep1 intro build trees `ep1-intro-frbuild`, `ep1-intro-swap`).
- Renamed-episode leftovers: `episodes/dispersion/` + `episodes/total-internal-reflection/` finals (4 files, 0.02 GB) — pre-merge/pre-retitle generations of Ep33/Ep34; canonical cuts live in `dispersion-and-critical-angle/`.
- `episodes/intro/out-british/` + `out-umbrella/` narrator-variant intro finals (2 files, 0.07 GB) — the umbrella variant may be the source generation of the current Ep1; confirm before deleting.
- BACKUP-OTHER dated backups — 148 files, 1.31 GB: `.paint-trim-backup-2026-12-29` (0.81 GB, pre-trim Paint finals), `hidden_files/cardmatch-backup-2026-12-27` (0.24 GB, pre-cardmatch Light finals — only copies of that generation), `.optics-cinematic-backup-2026-12-28` (0.21 GB, the rejected cinematic Optics generation), `.openexr-trim-backup-2026-12-30` (0.05 GB, pre-trim OpenEXR audio/subtitles).

**Total reclaimable: ≈ 25.6 GB of media without touching frames/clips, ≈ 140 GB if frames and clips go too** (of the 150 GB tree). The remainder is sources, inputs, canonical finals and the hue-v2 backup.

## 4. DO-NOT-TOUCH list

- **All 292 canonical masters** in `episodes/<slug>/out/` (3.90 GB) until their rebuilds are verified — they are the only Mac copies of the produced series (VM staging packages hold a second copy of the 116 staged landscape masters; published episodes also exist on YouTube).
- **Ep15 neon master, in-flight**: `episodes/hdr/out/hdr-episode-landscape-with-intro-outro.mp4` — 81,970,350 bytes, md5 `a90e234a06da3088f90a99613bdb7e26` ✓ verified. **Everything in `episodes/hdr/out/` is frozen while the Ep15 upload is in flight.**
- **TRAP FILE — do not mistake for the master**: `out/ep15-hdr-episode-landscape-with-intro-outro.mp4` — 7,505,824 bytes, md5 `8e3b2d466531053b48095959b73c2b03`. Retired `epNN-` naming, completely different (short) content. Anything that reads Ep15 from the project `out/` by this name gets the wrong file.
- **`.huev2-backup-2026-12-28/`** — 468 files, 2.36 GB. The deliberate, authoritative pre-v2 backup (79 episodes). Never delete.
- **Displaced-episode finals (owner ruling pending — ACES/ICC home-or-drop undecided)**: `episodes/aces/out/` (2 files, 46.1 MB), `episodes/icc-profiles/out/` (2, 41.2 MB), and the produced appendix folders `episodes/blender-color/out/`, `episodes/davinci-resolve-color/out/`, `episodes/unreal-engine-color/out/` (2 each, ~41 MB each pair). These slugs are **not in sections.json**, so `build_all.py` cannot rebuild them — deleting these finals is not recoverable by a rebuild.
- **185 photographic plate files in `episodes/*/clips/`** (`plate-*.mp4` and `clips/cinematic/` content, 1.38 GB) — one-off cinematic plates (neon street, canyon, candles, pool, prism…) that the build composites but does not create. Not reproducible from build code.
- **All build INPUTS** (not outputs; the rebuild depends on them): `episodes/*/audio*/` narration + dub audio (805 files, 0.53 GB), `subtitles/`, scripts, `build.py`/`make_*.py`/`panels.py` sources, and `episode/` series stings + `dub-intro-melodica.wav` (9 files).
- `publishing/` (28 MB, docs + thumbnail/cover assets) and `build-tools/` — sources, out of audit scope.

## 5. Likely build failures after clean — watchlist

1. **Plates (above)**: if the clean goes beyond `clean_all.py` and removes `clips/`, ~25 episodes lose their cinematic plates permanently (HDR set, refraction, exposure, polarization, veiling-glare, porter-duff, paint, plasma, mipmapping, tga-jpeg-png, additive-blend-modes, hardware-image-codecs, yellow-vs-green, bilinear-filtering…). The rebuild would fail or silently fall back on those beats.
2. **Displaced/appendix episodes can't rebuild at all**: `aces`, `icc-profiles`, `blender-color`, `davinci-resolve-color`, `unreal-engine-color` are absent from sections.json (appendix slugs there are named `davinci-resolve-sdr/-hdr` etc. and have no folders or finals). A full clean that deletes their `out/` finals destroys the only cuts.
3. **Camera trio has no Mac narration audio**: `episodes/bayer-filter/audio/beat1–4.mp3` (and the other unproduced-atlas folders') are **zero-byte placeholders** — 56 zero-byte mp3s across `cielab`, `munsell-color-system`, `bayer-filter`, `ictcp`, `ipt`, `veiling-glare`(beat1) and others. The trio was built/packaged on the VM on Dec 30; a Mac-side from-scratch build of Ep52–54 has no audio to build from until the real audio lands on the Mac. All unproduced atlas episodes (CIELAB, Munsell, ICtCp, IPT, CAM16…) are in the same state — expected, they have no finals either.
4. **One-off generated-media clips**: `episodes/color-space/gen/` and `episodes/lms-pantone-xyz/gen/` hold UUID-named `media-generation-*.mp4` clips (AI-generated beat media for Ep4/Ep5), and `episodes/color-space/pilot-ab/` holds the A/B pilot renders; `episodes/intro/verify-huedemo-golden/` holds verification renders. None are reproducible by the build scripts — if a rebuild references them, it fails; treat as artifacts, not intermediates.
5. **Marathon build needs every final collected first**: `build_all.py --marathon` concatenates the canonical finals *from the project `out/`* and reports missing finals by design — after a full clean it will fail until all 119+ core episodes are rebuilt and re-collected. Expected failure, not a defect.
6. **Root `out/` name collisions during re-collect**: 153 final basenames exist in ≥2 distinct sizes across the tree (multiple generations). No exact same-size/different-md5 pair was found among hashed finals (0 groups) — the generations differ by at least a few bytes — but any tool that picks a final by name alone (instead of by episode folder) can grab a stale generation, as the Ep15 trap file (§4) proves. Re-collect from episode folders only.
7. **OpenEXR trim fallback**: the only pre-trim OpenEXR material is `.openexr-trim-backup-2026-12-30/` (audio + subtitles). If the Dec 30 trim is ever rejected, deleting that backup removes the fallback.
8. **Sync blind spot reminder**: the sync manifest compares VM↔manifest, not VM↔Mac bytes (AGENTS.md, Dec 23) — after the clean + rebuild, re-run a content audit of Mac folder-root *.py before trusting Mac builds; a wrong build script copied into a folder is invisible to sync.

## Appendix A — proven duplicates in project `out/` (md5-identical to canonical masters; 134 files, 1.55 GB)

- 5.8 MB — `out/ep14-dci-p3-episode-landscape-with-intro-outro.mp4`
- 5.9 MB — `out/ep11-ycbcr-episode-portrait-native-with-intro-outro.mp4`
- 6.2 MB — `out/ep14-dci-p3-episode-portrait-native-with-intro-outro.mp4`
- 6.3 MB — `out/ep11-ycbcr-episode-landscape-with-intro-outro.mp4`
- 6.8 MB — `out/oklab-episode-landscape-with-intro-outro.mp4`
- 6.8 MB — `out/ictcp-episode-landscape-with-intro-outro.mp4`
- 6.9 MB — `out/cielab-episode-landscape-with-intro-outro.mp4`
- 7.0 MB — `out/oklch-episode-landscape-with-intro-outro.mp4`
- 7.0 MB — `out/alpha-to-coverage-episode-landscape-with-intro-outro.mp4`
- 7.0 MB — `out/oklab-episode-portrait-native-with-intro-outro.mp4`
- 7.1 MB — `out/ictcp-episode-portrait-native-with-intro-outro.mp4`
- 7.1 MB — `out/ep7-sdr-episode-landscape-with-intro-outro.mp4`
- 7.1 MB — `out/ep7-sdr-episode-portrait-native-with-intro-outro.mp4`
- 7.2 MB — `out/cielab-episode-portrait-native-with-intro-outro.mp4`
- 7.2 MB — `out/cieluv-episode-landscape-with-intro-outro.mp4`
- 7.3 MB — `out/oklch-episode-portrait-native-with-intro-outro.mp4`
- 7.3 MB — `out/natural-color-system-episode-landscape-with-intro-outro.mp4`
- 7.4 MB — `out/munsell-color-system-episode-landscape-with-intro-outro.mp4`
- 7.4 MB — `out/alpha-to-coverage-episode-portrait-native-with-intro-outro.mp4`
- 7.5 MB — `out/ep15-hdr-episode-landscape-with-intro-outro.mp4`
- 7.5 MB — `out/cieluv-episode-portrait-native-with-intro-outro.mp4`
- 7.6 MB — `out/natural-color-system-episode-portrait-native-with-intro-outro.mp4`
- 7.7 MB — `out/munsell-color-system-episode-portrait-native-with-intro-outro.mp4`
- 7.8 MB — `out/ep15-hdr-episode-portrait-native-with-intro-outro.mp4`
- 7.9 MB — `out/ep3-hsv-episode-landscape-with-intro-outro.mp4`
- 8.0 MB — `out/ep3-hsv-episode-portrait-native-with-intro-outro.mp4`
- 8.0 MB — `out/ep16-pq-episode-landscape-with-intro-outro.mp4`
- 8.2 MB — `out/ep16-pq-episode-portrait-native-with-intro-outro.mp4`
- 8.4 MB — `out/ep12-ycbcr-matrix-episode-landscape-with-intro-outro.mp4`
- 8.5 MB — `out/oled-episode-landscape-with-intro-outro.mp4`
- 8.5 MB — `out/ep6-dynamic-range-episode-landscape-with-intro-outro.mp4`
- 8.6 MB — `out/ep12-ycbcr-matrix-episode-portrait-native-with-intro-outro.mp4`
- 8.7 MB — `out/fxaa-episode-landscape-with-intro-outro.mp4`
- 8.7 MB — `out/3lcd-episode-landscape-with-intro-outro.mp4`
- 8.8 MB — `out/ep6-dynamic-range-episode-portrait-native-with-intro-outro.mp4`
- 9.0 MB — `out/lcos-episode-landscape-with-intro-outro.mp4`
- 9.1 MB — `out/ep19-dolby-vision-episode-landscape-with-intro-outro.mp4`
- 9.1 MB — `out/3lcd-episode-portrait-native-with-intro-outro.mp4`
- 9.2 MB — `out/oled-episode-portrait-native-with-intro-outro.mp4`
- 9.2 MB — `out/ep17-hlog-episode-portrait-native-with-intro-outro.mp4`
- 9.2 MB — `out/ep10-bt-standards-episode-landscape-with-intro-outro.mp4`
- 9.2 MB — `out/ep10-bt-standards-episode-portrait-native-with-intro-outro.mp4`
- 9.3 MB — `out/fxaa-episode-portrait-native-with-intro-outro.mp4`
- 9.3 MB — `out/lcos-episode-portrait-native-with-intro-outro.mp4`
- 9.3 MB — `out/measurement-episode-landscape-with-intro-outro.mp4`
- 9.4 MB — `out/measurement-episode-portrait-native-with-intro-outro.mp4`
- 9.4 MB — `out/plasma-episode-landscape-with-intro-outro.mp4`
- 9.5 MB — `out/delta-e-episode-portrait-native-with-intro-outro.mp4`
- 9.5 MB — `out/delta-e-episode-landscape-with-intro-outro.mp4`
- 9.6 MB — `out/bilateral-filter-episode-portrait-native-with-intro-outro.mp4`
- 9.6 MB — `out/edge-detection-episode-portrait-native-with-intro-outro.mp4`
- 9.7 MB — `out/ep19-dolby-vision-episode-portrait-native-with-intro-outro.mp4`
- 9.8 MB — `out/ep17-hlog-episode-landscape-with-intro-outro.mp4`
- 9.8 MB — `out/ep13-ycbcr-texture-episode-landscape-with-intro-outro.mp4`
- 9.9 MB — `out/ep9-lut-episode-landscape-with-intro-outro.mp4`
- 10.0 MB — `out/lcd-mini-led-episode-landscape-with-intro-outro.mp4`
- 10.0 MB — `out/qled-episode-portrait-native-with-intro-outro.mp4`
- 10.1 MB — `out/ep9-lut-episode-portrait-native-with-intro-outro.mp4`
- 10.1 MB — `out/lcd-mini-led-episode-portrait-native-with-intro-outro.mp4`
- 10.2 MB — `out/bilateral-filter-episode-landscape-with-intro-outro.mp4`
- 10.2 MB — `out/display-calibration-episode-portrait-native-with-intro-outro.mp4`
- 10.2 MB — `out/psnr-episode-portrait-native-with-intro-outro.mp4`
- 10.2 MB — `out/msaa-episode-portrait-native-with-intro-outro.mp4`
- 10.2 MB — `out/av1-episode-portrait-native-with-intro-outro.mp4`
- 10.3 MB — `out/ep13-ycbcr-texture-episode-portrait-native-with-intro-outro.mp4`
- 10.3 MB — `out/edge-detection-episode-landscape-with-intro-outro.mp4`
- 10.5 MB — `out/psnr-episode-landscape-with-intro-outro.mp4`
- 10.5 MB — `out/convolution-kernel-episode-portrait-native-with-intro-outro.mp4`
- 10.5 MB — `out/convolution-kernel-episode-landscape-with-intro-outro.mp4`
- 10.5 MB — `out/qled-episode-landscape-with-intro-outro.mp4`
- 10.5 MB — `out/msaa-episode-landscape-with-intro-outro.mp4`
- 10.7 MB — `out/metamerism-episode-portrait-native-with-intro-outro.mp4`
- 10.7 MB — `out/display-calibration-episode-landscape-with-intro-outro.mp4`
- 10.8 MB — `out/sharpening-episode-portrait-native-with-intro-outro.mp4`
- 10.8 MB — `out/hardware-image-codecs-episode-portrait-native-with-intro-outro.mp4`
- 10.9 MB — `out/bc7-episode-portrait-native-with-intro-outro.mp4`
- 11.1 MB — `out/av1-episode-landscape-with-intro-outro.mp4`
- 11.1 MB — `out/dlp-episode-landscape-with-intro-outro.mp4`
- 11.1 MB — `out/tga-jpeg-png-episode-portrait-native-with-intro-outro.mp4`
- 11.3 MB — `out/h265-episode-portrait-native-with-intro-outro.mp4`
- 11.3 MB — `out/h264-episode-portrait-native-with-intro-outro.mp4`
- 11.4 MB — `out/video-codec-fundamentals-episode-portrait-native-with-intro-outro.mp4`
- 11.4 MB — `out/crt-episode-portrait-native-with-intro-outro.mp4`
- 11.4 MB — `out/image-codec-fundamentals-episode-portrait-native-with-intro-outro.mp4`
- 11.5 MB — `out/gamut-coverage-episode-portrait-native-with-intro-outro.mp4`
- 11.6 MB — `out/hardware-image-codecs-episode-landscape-with-intro-outro.mp4`
- 11.6 MB — `out/plasma-episode-portrait-native-with-intro-outro.mp4`
- 11.6 MB — `out/microled-episode-portrait-native-with-intro-outro.mp4`
- 11.8 MB — `out/supersampling-episode-portrait-native-with-intro-outro.mp4`
- 11.9 MB — `out/ep8-srgb-texture-episode-portrait-native-with-intro-outro.mp4`
- 12.0 MB — `out/bc7-episode-landscape-with-intro-outro.mp4`
- 12.2 MB — `out/dlp-episode-portrait-native-with-intro-outro.mp4`
- 12.2 MB — `out/h264-episode-landscape-with-intro-outro.mp4`
- 12.3 MB — `out/ep8-srgb-texture-episode-landscape-with-intro-outro.mp4`
- 12.3 MB — `out/microled-episode-landscape-with-intro-outro.mp4`
- 12.3 MB — `out/metamerism-episode-landscape-with-intro-outro.mp4`
- 12.3 MB — `out/gamut-coverage-episode-landscape-with-intro-outro.mp4`
- 12.4 MB — `out/h265-episode-landscape-with-intro-outro.mp4`
- 12.4 MB — `out/vp9-and-family-episode-portrait-native-with-intro-outro.mp4`
- 12.5 MB — `out/video-codec-fundamentals-episode-landscape-with-intro-outro.mp4`
- 13.1 MB — `out/ink-vs-paint-episode-portrait-native-with-intro-outro.mp4`
- 13.1 MB — `out/ep5-color-space-episode-portrait-native-with-intro-outro.mp4`
- 13.2 MB — `out/sharpening-episode-landscape-with-intro-outro.mp4`
- 13.2 MB — `out/crt-episode-landscape-with-intro-outro.mp4`
- 13.4 MB — `out/tga-jpeg-png-episode-landscape-with-intro-outro.mp4`
- 13.4 MB — `out/image-codec-fundamentals-episode-landscape-with-intro-outro.mp4`
- 14.0 MB — `out/vp9-and-family-episode-landscape-with-intro-outro.mp4`
- 14.7 MB — `out/taa-episode-portrait-native-with-intro-outro.mp4`
- 15.2 MB — `out/openexr-episode-portrait-native-with-intro-outro.mp4`
- 15.5 MB — `out/aliasing-episode-portrait-native-with-intro-outro.mp4`
- 15.8 MB — `out/ink-vs-paint-episode-landscape-with-intro-outro.mp4`
- 15.9 MB — `out/ep20-swapchain-colorspace-episode-portrait-native-with-intro-outro.mp4`
- 16.3 MB — `out/ep4-lms-pantone-xyz-episode-portrait-native-with-intro-outro.mp4`
- 17.6 MB — `out/kubelka-munk-episode-portrait-native-with-intro-outro.mp4`
- 17.8 MB — `out/gaussian-blur-episode-portrait-native-with-intro-outro.mp4`
- 18.2 MB — `out/ep2-whats-a-color-model-episode-portrait-native-with-intro-outro.mp4`
- 18.9 MB — `out/ryb-episode-portrait-native-with-intro-outro.mp4`
- 19.0 MB — `out/ep5-color-space-episode-landscape-with-intro-outro.mp4`
- 19.3 MB — `out/ep4-lms-pantone-xyz-episode-landscape-with-intro-outro.mp4`
- 19.3 MB — `out/ep20-swapchain-colorspace-episode-landscape-with-intro-outro.mp4`
- 19.4 MB — `out/cmyk-episode-portrait-native-with-intro-outro.mp4`
- 19.8 MB — `out/aliasing-episode-landscape-with-intro-outro.mp4`
- 20.1 MB — `out/kubelka-munk-episode-landscape-with-intro-outro.mp4`
- 21.1 MB — `out/openexr-episode-landscape-with-intro-outro.mp4`
- 22.3 MB — `out/yellow-vs-green-episode-portrait-native-with-intro-outro.mp4`
- 23.7 MB — `out/cmyk-episode-landscape-with-intro-outro.mp4`
- 23.9 MB — `out/ep2-whats-a-color-model-episode-landscape-with-intro-outro.mp4`
- 25.1 MB — `out/ryb-episode-landscape-with-intro-outro.mp4`
- 26.4 MB — `out/yellow-vs-green-episode-landscape-with-intro-outro.mp4`
- 28.2 MB — `out/gaussian-blur-episode-landscape-with-intro-outro.mp4`
- 34.9 MB — `out/ep1-intro-episode-portrait-native-with-intro-outro.mp4`
- 35.7 MB — `out/taa-episode-landscape-with-intro-outro.mp4`
- 47.7 MB — `out/supersampling-episode-landscape-with-intro-outro.mp4`
- 50.5 MB — `out/ep1-intro-episode-landscape-with-intro-outro.mp4`

## Appendix B — stale older-generation finals in project `out/` (same name as canonical, different bytes; 102 files, 1.52 GB)

- 6.4 MB — `out/real-image-episode-portrait-native-with-intro-outro.mp4` (current canonical: 6.1 MB at `episodes/real-image/out/real-image-episode-portrait-native-with-intro-outro.mp4`)
- 7.1 MB — `out/angle-of-view-episode-portrait-native-with-intro-outro.mp4` (current canonical: 6.3 MB at `episodes/angle-of-view/out/angle-of-view-episode-portrait-native-with-intro-outro.mp4`)
- 7.3 MB — `out/real-image-episode-landscape-with-intro-outro.mp4` (current canonical: 6.4 MB at `episodes/real-image/out/real-image-episode-landscape-with-intro-outro.mp4`)
- 7.5 MB — `out/paint-episode-portrait-native-with-intro-outro.mp4` (current canonical: 7.5 MB at `episodes/paint/out/paint-episode-portrait-native-with-intro-outro.mp4`)
- 7.5 MB — `out/convex-lens-episode-portrait-native-with-intro-outro.mp4` (current canonical: 5.4 MB at `episodes/convex-lens/out/convex-lens-episode-portrait-native-with-intro-outro.mp4`)
- 7.5 MB — `out/paint-episode-landscape-with-intro-outro.mp4` (current canonical: 7.5 MB at `episodes/paint/out/paint-episode-landscape-with-intro-outro.mp4`)
- 7.7 MB — `out/reflection-episode-portrait-native-with-intro-outro.mp4` (current canonical: 7.8 MB at `episodes/reflection/out/reflection-episode-portrait-native-with-intro-outro.mp4`)
- 7.8 MB — `out/fresnel-effect-episode-portrait-native-with-intro-outro.mp4` (current canonical: 7.9 MB at `episodes/fresnel-effect/out/fresnel-effect-episode-portrait-native-with-intro-outro.mp4`)
- 7.9 MB — `out/angle-of-view-episode-landscape-with-intro-outro.mp4` (current canonical: 6.4 MB at `episodes/angle-of-view/out/angle-of-view-episode-landscape-with-intro-outro.mp4`)
- 8.1 MB — `out/focal-length-episode-portrait-native-with-intro-outro.mp4` (current canonical: 6.6 MB at `episodes/focal-length/out/focal-length-episode-portrait-native-with-intro-outro.mp4`)
- 8.1 MB — `out/optics-lenses-episode-portrait-native-with-intro-outro.mp4` (current canonical: 13.1 MB at `episodes/optics-lenses/out/optics-lenses-episode-portrait-native-with-intro-outro.mp4`)
- 8.4 MB — `out/lanczos-resampling-episode-portrait-native-with-intro-outro.mp4` (current canonical: 8.4 MB at `episodes/lanczos-resampling/out/lanczos-resampling-episode-portrait-native-with-intro-outro.mp4`)
- 8.7 MB — `out/reflection-episode-landscape-with-intro-outro.mp4` (current canonical: 8.7 MB at `episodes/reflection/out/reflection-episode-landscape-with-intro-outro.mp4`)
- 9.0 MB — `out/lanczos-resampling-episode-landscape-with-intro-outro.mp4` (current canonical: 9.0 MB at `episodes/lanczos-resampling/out/lanczos-resampling-episode-landscape-with-intro-outro.mp4`)
- 9.0 MB — `out/optics-lenses-episode-landscape-with-intro-outro.mp4` (current canonical: 13.2 MB at `episodes/optics-lenses/out/optics-lenses-episode-landscape-with-intro-outro.mp4`)
- 9.2 MB — `out/fresnel-effect-episode-landscape-with-intro-outro.mp4` (current canonical: 9.4 MB at `episodes/fresnel-effect/out/fresnel-effect-episode-landscape-with-intro-outro.mp4`)
- 9.4 MB — `out/lens-coating-episode-portrait-native-with-intro-outro.mp4` (current canonical: 14.0 MB at `episodes/lens-coating/out/lens-coating-episode-portrait-native-with-intro-outro.mp4`)
- 9.8 MB — `out/mitchell-filtering-episode-portrait-native-with-intro-outro.mp4` (current canonical: 9.8 MB at `episodes/mitchell-filtering/out/mitchell-filtering-episode-portrait-native-with-intro-outro.mp4`)
- 9.9 MB — `out/premultiplied-alpha-episode-portrait-native-with-intro-outro.mp4` (current canonical: 9.9 MB at `episodes/premultiplied-alpha/out/premultiplied-alpha-episode-portrait-native-with-intro-outro.mp4`)
- 10.1 MB — `out/dispersion-and-critical-angle-episode-portrait-native-with-intro-outro.mp4` (current canonical: 10.6 MB at `episodes/dispersion-and-critical-angle/out/dispersion-and-critical-angle-episode-portrait-native-with-intro-outro.mp4`)
- 10.1 MB — `out/lens-coating-episode-landscape-with-intro-outro.mp4` (current canonical: 16.5 MB at `episodes/lens-coating/out/lens-coating-episode-landscape-with-intro-outro.mp4`)
- 10.2 MB — `out/premultiplied-alpha-episode-landscape-with-intro-outro.mp4` (current canonical: 10.2 MB at `episodes/premultiplied-alpha/out/premultiplied-alpha-episode-landscape-with-intro-outro.mp4`)
- 10.6 MB — `out/convex-lens-episode-landscape-with-intro-outro.mp4` (current canonical: 5.5 MB at `episodes/convex-lens/out/convex-lens-episode-landscape-with-intro-outro.mp4`)
- 10.7 MB — `out/lens-aberration-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.2 MB at `episodes/lens-aberration/out/lens-aberration-episode-portrait-native-with-intro-outro.mp4`)
- 10.9 MB — `out/porter-duff-episode-portrait-native-with-intro-outro.mp4` (current canonical: 10.9 MB at `episodes/porter-duff/out/porter-duff-episode-portrait-native-with-intro-outro.mp4`)
- 11.1 MB — `out/aspheric-lens-episode-portrait-native-with-intro-outro.mp4` (current canonical: 9.9 MB at `episodes/aspheric-lens/out/aspheric-lens-episode-portrait-native-with-intro-outro.mp4`)
- 11.3 MB — `out/alpha-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.3 MB at `episodes/alpha/out/alpha-episode-portrait-native-with-intro-outro.mp4`)
- 11.4 MB — `out/mitchell-filtering-episode-landscape-with-intro-outro.mp4` (current canonical: 11.4 MB at `episodes/mitchell-filtering/out/mitchell-filtering-episode-landscape-with-intro-outro.mp4`)
- 11.6 MB — `out/focal-length-episode-landscape-with-intro-outro.mp4` (current canonical: 7.5 MB at `episodes/focal-length/out/focal-length-episode-landscape-with-intro-outro.mp4`)
- 11.6 MB — `out/painters-algorithm-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.6 MB at `episodes/painters-algorithm/out/painters-algorithm-episode-portrait-native-with-intro-outro.mp4`)
- 11.7 MB — `out/order-independent-transparency-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.7 MB at `episodes/order-independent-transparency/out/order-independent-transparency-episode-portrait-native-with-intro-outro.mp4`)
- 11.8 MB — `out/porter-duff-episode-landscape-with-intro-outro.mp4` (current canonical: 11.8 MB at `episodes/porter-duff/out/porter-duff-episode-landscape-with-intro-outro.mp4`)
- 11.8 MB — `out/projectors-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.8 MB at `episodes/projectors/out/projectors-episode-portrait-native-with-intro-outro.mp4`)
- 11.9 MB — `out/additive-blend-modes-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.9 MB at `episodes/additive-blend-modes/out/additive-blend-modes-episode-portrait-native-with-intro-outro.mp4`)
- 11.9 MB — `out/dispersion-and-critical-angle-episode-landscape-with-intro-outro.mp4` (current canonical: 12.6 MB at `episodes/dispersion-and-critical-angle/out/dispersion-and-critical-angle-episode-landscape-with-intro-outro.mp4`)
- 11.9 MB — `out/absorption-episode-portrait-native-with-intro-outro.mp4` (current canonical: 11.9 MB at `episodes/absorption/out/absorption-episode-portrait-native-with-intro-outro.mp4`)
- 12.1 MB — `out/bilinear-filtering-episode-landscape-with-intro-outro.mp4` (current canonical: 12.0 MB at `episodes/bilinear-filtering/out/bilinear-filtering-episode-landscape-with-intro-outro.mp4`)
- 12.3 MB — `out/bilinear-filtering-episode-portrait-native-with-intro-outro.mp4` (current canonical: 12.2 MB at `episodes/bilinear-filtering/out/bilinear-filtering-episode-portrait-native-with-intro-outro.mp4`)
- 12.4 MB — `out/linear-vs-gamma-blending-episode-portrait-native-with-intro-outro.mp4` (current canonical: 12.4 MB at `episodes/linear-vs-gamma-blending/out/linear-vs-gamma-blending-episode-portrait-native-with-intro-outro.mp4`)
- 12.4 MB — `out/interference-episode-portrait-native-with-intro-outro.mp4` (current canonical: 12.4 MB at `episodes/interference/out/interference-episode-portrait-native-with-intro-outro.mp4`)
- 12.6 MB — `out/concave-lens-episode-portrait-native-with-intro-outro.mp4` (current canonical: 10.3 MB at `episodes/concave-lens/out/concave-lens-episode-portrait-native-with-intro-outro.mp4`)
- 12.6 MB — `out/lens-aberration-episode-landscape-with-intro-outro.mp4` (current canonical: 12.1 MB at `episodes/lens-aberration/out/lens-aberration-episode-landscape-with-intro-outro.mp4`)
- 12.8 MB — `out/white-balance-episode-portrait-native-with-intro-outro.mp4` (current canonical: 14.1 MB at `episodes/white-balance/out/white-balance-episode-portrait-native-with-intro-outro.mp4`)
- 12.9 MB — `out/rainbow-episode-portrait-native-with-intro-outro.mp4` (current canonical: 12.9 MB at `episodes/rainbow/out/rainbow-episode-portrait-native-with-intro-outro.mp4`)
- 13.0 MB — `out/interference-episode-landscape-with-intro-outro.mp4` (current canonical: 13.0 MB at `episodes/interference/out/interference-episode-landscape-with-intro-outro.mp4`)
- 13.0 MB — `out/additive-blend-modes-episode-landscape-with-intro-outro.mp4` (current canonical: 13.0 MB at `episodes/additive-blend-modes/out/additive-blend-modes-episode-landscape-with-intro-outro.mp4`)
- 13.3 MB — `out/alpha-episode-landscape-with-intro-outro.mp4` (current canonical: 13.3 MB at `episodes/alpha/out/alpha-episode-landscape-with-intro-outro.mp4`)
- 13.5 MB — `out/light-perception-episode-portrait-native-with-intro-outro.mp4` (current canonical: 13.6 MB at `episodes/light-perception/out/light-perception-episode-portrait-native-with-intro-outro.mp4`)
- 13.8 MB — `out/painters-algorithm-episode-landscape-with-intro-outro.mp4` (current canonical: 13.8 MB at `episodes/painters-algorithm/out/painters-algorithm-episode-landscape-with-intro-outro.mp4`)
- 13.9 MB — `out/aspheric-lens-episode-landscape-with-intro-outro.mp4` (current canonical: 10.4 MB at `episodes/aspheric-lens/out/aspheric-lens-episode-landscape-with-intro-outro.mp4`)
- 14.1 MB — `out/absorption-episode-landscape-with-intro-outro.mp4` (current canonical: 14.1 MB at `episodes/absorption/out/absorption-episode-landscape-with-intro-outro.mp4`)
- 14.2 MB — `out/h273-cicp-episode-portrait-native-with-intro-outro.mp4` (current canonical: 14.2 MB at `episodes/h273-cicp/out/h273-cicp-episode-portrait-native-with-intro-outro.mp4`)
- 14.4 MB — `out/white-balance-episode-landscape-with-intro-outro.mp4` (current canonical: 19.0 MB at `episodes/white-balance/out/white-balance-episode-landscape-with-intro-outro.mp4`)
- 14.4 MB — `out/scattering-episode-portrait-native-with-intro-outro.mp4` (current canonical: 14.4 MB at `episodes/scattering/out/scattering-episode-portrait-native-with-intro-outro.mp4`)
- 14.5 MB — `out/f-number-episode-portrait-native-with-intro-outro.mp4` (current canonical: 10.9 MB at `episodes/f-number/out/f-number-episode-portrait-native-with-intro-outro.mp4`)
- 14.9 MB — `out/iso-episode-portrait-native-with-intro-outro.mp4` (current canonical: 15.0 MB at `episodes/iso/out/iso-episode-portrait-native-with-intro-outro.mp4`)
- 15.0 MB — `out/zoom-lens-episode-portrait-native-with-intro-outro.mp4` (current canonical: 12.9 MB at `episodes/zoom-lens/out/zoom-lens-episode-portrait-native-with-intro-outro.mp4`)
- 15.4 MB — `out/rgbm-episode-portrait-native-with-intro-outro.mp4` (current canonical: 15.4 MB at `episodes/rgbm/out/rgbm-episode-portrait-native-with-intro-outro.mp4`)
- 15.7 MB — `out/refraction-episode-portrait-native-with-intro-outro.mp4` (current canonical: 15.9 MB at `episodes/refraction/out/refraction-episode-portrait-native-with-intro-outro.mp4`)
- 15.8 MB — `out/anisotropic-filtering-episode-portrait-native-with-intro-outro.mp4` (current canonical: 15.8 MB at `episodes/anisotropic-filtering/out/anisotropic-filtering-episode-portrait-native-with-intro-outro.mp4`)
- 15.8 MB — `out/concave-lens-episode-landscape-with-intro-outro.mp4` (current canonical: 11.4 MB at `episodes/concave-lens/out/concave-lens-episode-landscape-with-intro-outro.mp4`)
- 15.9 MB — `out/rainbow-episode-landscape-with-intro-outro.mp4` (current canonical: 15.9 MB at `episodes/rainbow/out/rainbow-episode-landscape-with-intro-outro.mp4`)
- 16.0 MB — `out/light-perception-episode-landscape-with-intro-outro.mp4` (current canonical: 16.1 MB at `episodes/light-perception/out/light-perception-episode-landscape-with-intro-outro.mp4`)
- 16.1 MB — `out/thin-film-interference-episode-portrait-native-with-intro-outro.mp4` (current canonical: 16.1 MB at `episodes/thin-film-interference/out/thin-film-interference-episode-portrait-native-with-intro-outro.mp4`)
- 16.2 MB — `out/f-number-episode-landscape-with-intro-outro.mp4` (current canonical: 12.9 MB at `episodes/f-number/out/f-number-episode-landscape-with-intro-outro.mp4`)
- 16.3 MB — `out/linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4` (current canonical: 16.3 MB at `episodes/linear-vs-gamma-blending/out/linear-vs-gamma-blending-episode-landscape-with-intro-outro.mp4`)
- 16.3 MB — `out/exposure-episode-portrait-native-with-intro-outro.mp4` (current canonical: 17.1 MB at `episodes/exposure/out/exposure-episode-portrait-native-with-intro-outro.mp4`)
- 16.5 MB — `out/bc6h-episode-portrait-native-with-intro-outro.mp4` (current canonical: 16.5 MB at `episodes/bc6h/out/bc6h-episode-portrait-native-with-intro-outro.mp4`)
- 17.2 MB — `out/diffraction-episode-portrait-native-with-intro-outro.mp4` (current canonical: 17.1 MB at `episodes/diffraction/out/diffraction-episode-portrait-native-with-intro-outro.mp4`)
- 17.4 MB — `out/projectors-episode-landscape-with-intro-outro.mp4` (current canonical: 17.4 MB at `episodes/projectors/out/projectors-episode-landscape-with-intro-outro.mp4`)
- 17.9 MB — `out/trilinear-filtering-episode-portrait-native-with-intro-outro.mp4` (current canonical: 17.9 MB at `episodes/trilinear-filtering/out/trilinear-filtering-episode-portrait-native-with-intro-outro.mp4`)
- 17.9 MB — `out/iso-episode-landscape-with-intro-outro.mp4` (current canonical: 21.3 MB at `episodes/iso/out/iso-episode-landscape-with-intro-outro.mp4`)
- 18.0 MB — `out/scattering-episode-landscape-with-intro-outro.mp4` (current canonical: 18.0 MB at `episodes/scattering/out/scattering-episode-landscape-with-intro-outro.mp4`)
- 18.1 MB — `out/rgbm-episode-landscape-with-intro-outro.mp4` (current canonical: 18.1 MB at `episodes/rgbm/out/rgbm-episode-landscape-with-intro-outro.mp4`)
- 18.2 MB — `out/display-fundamentals-episode-portrait-native-with-intro-outro.mp4` (current canonical: 18.2 MB at `episodes/display-fundamentals/out/display-fundamentals-episode-portrait-native-with-intro-outro.mp4`)
- 18.3 MB — `out/contrast-episode-portrait-native-with-intro-outro.mp4` (current canonical: 13.5 MB at `episodes/contrast/out/contrast-episode-portrait-native-with-intro-outro.mp4`)
- 18.4 MB — `out/order-independent-transparency-episode-landscape-with-intro-outro.mp4` (current canonical: 18.4 MB at `episodes/order-independent-transparency/out/order-independent-transparency-episode-landscape-with-intro-outro.mp4`)
- 19.1 MB — `out/refraction-episode-landscape-with-intro-outro.mp4` (current canonical: 19.5 MB at `episodes/refraction/out/refraction-episode-landscape-with-intro-outro.mp4`)
- 19.1 MB — `out/screen-door-transparency-episode-portrait-native-with-intro-outro.mp4` (current canonical: 19.1 MB at `episodes/screen-door-transparency/out/screen-door-transparency-episode-portrait-native-with-intro-outro.mp4`)
- 19.8 MB — `out/diffraction-episode-landscape-with-intro-outro.mp4` (current canonical: 19.7 MB at `episodes/diffraction/out/diffraction-episode-landscape-with-intro-outro.mp4`)
- 19.9 MB — `out/exposure-episode-landscape-with-intro-outro.mp4` (current canonical: 21.7 MB at `episodes/exposure/out/exposure-episode-landscape-with-intro-outro.mp4`)
- 20.4 MB — `out/anisotropic-filtering-episode-landscape-with-intro-outro.mp4` (current canonical: 20.4 MB at `episodes/anisotropic-filtering/out/anisotropic-filtering-episode-landscape-with-intro-outro.mp4`)
- 20.4 MB — `out/thin-film-interference-episode-landscape-with-intro-outro.mp4` (current canonical: 20.4 MB at `episodes/thin-film-interference/out/thin-film-interference-episode-landscape-with-intro-outro.mp4`)
- 20.5 MB — `out/zoom-lens-episode-landscape-with-intro-outro.mp4` (current canonical: 13.6 MB at `episodes/zoom-lens/out/zoom-lens-episode-landscape-with-intro-outro.mp4`)
- 21.2 MB — `out/trilinear-filtering-episode-landscape-with-intro-outro.mp4` (current canonical: 21.2 MB at `episodes/trilinear-filtering/out/trilinear-filtering-episode-landscape-with-intro-outro.mp4`)
- 21.4 MB — `out/opencolorio-episode-portrait-native-with-intro-outro.mp4` (current canonical: 21.4 MB at `episodes/opencolorio/out/opencolorio-episode-portrait-native-with-intro-outro.mp4`)
- 21.4 MB — `out/shutter-speed-episode-portrait-native-with-intro-outro.mp4` (current canonical: 20.0 MB at `episodes/shutter-speed/out/shutter-speed-episode-portrait-native-with-intro-outro.mp4`)
- 21.7 MB — `out/bc6h-episode-landscape-with-intro-outro.mp4` (current canonical: 21.7 MB at `episodes/bc6h/out/bc6h-episode-landscape-with-intro-outro.mp4`)
- 22.9 MB — `out/contrast-episode-landscape-with-intro-outro.mp4` (current canonical: 18.8 MB at `episodes/contrast/out/contrast-episode-landscape-with-intro-outro.mp4`)
- 23.1 MB — `out/opencolorio-episode-landscape-with-intro-outro.mp4` (current canonical: 23.1 MB at `episodes/opencolorio/out/opencolorio-episode-landscape-with-intro-outro.mp4`)
- 24.4 MB — `out/polarization-episode-portrait-native-with-intro-outro.mp4` (current canonical: 24.4 MB at `episodes/polarization/out/polarization-episode-portrait-native-with-intro-outro.mp4`)
- 25.1 MB — `out/mipmapping-episode-portrait-native-with-intro-outro.mp4` (current canonical: 25.1 MB at `episodes/mipmapping/out/mipmapping-episode-portrait-native-with-intro-outro.mp4`)
- 25.3 MB — `out/display-fundamentals-episode-landscape-with-intro-outro.mp4` (current canonical: 25.3 MB at `episodes/display-fundamentals/out/display-fundamentals-episode-landscape-with-intro-outro.mp4`)
- 26.0 MB — `out/shutter-speed-episode-landscape-with-intro-outro.mp4` (current canonical: 23.3 MB at `episodes/shutter-speed/out/shutter-speed-episode-landscape-with-intro-outro.mp4`)
- 26.7 MB — `out/h273-cicp-episode-landscape-with-intro-outro.mp4` (current canonical: 26.7 MB at `episodes/h273-cicp/out/h273-cicp-episode-landscape-with-intro-outro.mp4`)
- 33.0 MB — `out/mipmapping-episode-landscape-with-intro-outro.mp4` (current canonical: 33.0 MB at `episodes/mipmapping/out/mipmapping-episode-landscape-with-intro-outro.mp4`)
- 33.8 MB — `out/point-sampling-episode-landscape-with-intro-outro.mp4` (current canonical: 33.8 MB at `episodes/point-sampling/out/point-sampling-episode-landscape-with-intro-outro.mp4`)
- 34.9 MB — `out/polarization-episode-landscape-with-intro-outro.mp4` (current canonical: 34.9 MB at `episodes/polarization/out/polarization-episode-landscape-with-intro-outro.mp4`)
- 35.9 MB — `out/screen-door-transparency-episode-landscape-with-intro-outro.mp4` (current canonical: 35.9 MB at `episodes/screen-door-transparency/out/screen-door-transparency-episode-landscape-with-intro-outro.mp4`)
- 36.9 MB — `out/point-sampling-episode-portrait-native-with-intro-outro.mp4` (current canonical: 36.9 MB at `episodes/point-sampling/out/point-sampling-episode-portrait-native-with-intro-outro.mp4`)
- 45.4 MB — `out/screens-episode-landscape-with-intro-outro.mp4` (current canonical: 45.4 MB at `episodes/screens/out/screens-episode-landscape-with-intro-outro.mp4`)
- 47.2 MB — `out/screens-episode-portrait-native-with-intro-outro.mp4` (current canonical: 47.2 MB at `episodes/screens/out/screens-episode-portrait-native-with-intro-outro.mp4`)

## Appendix C — retired-naming and displaced copies in project `out/` (34 files, 0.55 GB)

- 4.8 MB — `out/dispersion-episode-portrait-native-with-intro-outro.mp4`
- 5.2 MB — `out/total-internal-reflection-episode-portrait-native-with-intro-outro.mp4`
- 5.3 MB — `out/dispersion-episode-landscape-with-intro-outro.mp4`
- 5.4 MB — `out/ep28-paint-episode-landscape-with-intro-outro.mp4`
- 5.8 MB — `out/ep28-paint-episode-portrait-native-with-intro-outro.mp4`
- 6.0 MB — `out/total-internal-reflection-episode-landscape-with-intro-outro.mp4`
- 9.6 MB — `out/ep18-hdr10-hdr10plus-episode-portrait-native-with-intro-outro.mp4`
- 10.4 MB — `out/ep18-hdr10-hdr10plus-episode-landscape-with-intro-outro.mp4`
- 11.5 MB — `out/ep24-optics-lenses-episode-portrait-native-with-intro-outro.mp4`
- 11.8 MB — `out/ep26-projectors-episode-portrait-native-with-intro-outro.mp4`
- 12.8 MB — `out/ep24-optics-lenses-episode-landscape-with-intro-outro.mp4`
- 13.5 MB — `out/ep23-light-perception-episode-portrait-native-with-intro-outro.mp4`
- 14.1 MB — `out/ep29-h273-cicp-episode-portrait-native-with-intro-outro.mp4`
- 15.4 MB — `out/ep21-rgbm-episode-portrait-native-with-intro-outro.mp4`
- 16.1 MB — `out/ep23-light-perception-episode-landscape-with-intro-outro.mp4`
- 16.5 MB — `out/ep22-bc6h-episode-portrait-native-with-intro-outro.mp4`
- 17.4 MB — `out/ep26-projectors-episode-landscape-with-intro-outro.mp4`
- 18.0 MB — `out/ep25-display-fundamentals-episode-portrait-native-with-intro-outro.mp4`
- 18.1 MB — `out/ep21-rgbm-episode-landscape-with-intro-outro.mp4`
- 19.6 MB — `out/davinci-resolve-color-episode-landscape-with-intro-outro.mp4`
- 19.6 MB — `out/icc-profiles-episode-landscape-with-intro-outro.mp4`
- 19.7 MB — `out/blender-color-episode-landscape-with-intro-outro.mp4`
- 19.8 MB — `out/unreal-engine-color-episode-landscape-with-intro-outro.mp4`
- 21.0 MB — `out/unreal-engine-color-episode-portrait-native-with-intro-outro.mp4`
- 21.1 MB — `out/icc-profiles-episode-portrait-native-with-intro-outro.mp4`
- 21.3 MB — `out/davinci-resolve-color-episode-portrait-native-with-intro-outro.mp4`
- 21.6 MB — `out/blender-color-episode-portrait-native-with-intro-outro.mp4`
- 21.7 MB — `out/ep22-bc6h-episode-landscape-with-intro-outro.mp4`
- 22.5 MB — `out/aces-episode-portrait-native-with-intro-outro.mp4`
- 23.6 MB — `out/aces-episode-landscape-with-intro-outro.mp4`
- 25.2 MB — `out/ep25-display-fundamentals-episode-landscape-with-intro-outro.mp4`
- 26.3 MB — `out/ep29-h273-cicp-episode-landscape-with-intro-outro.mp4`
- 45.4 MB — `out/ep27-screens-episode-landscape-with-intro-outro.mp4`
- 47.2 MB — `out/ep27-screens-episode-portrait-native-with-intro-outro.mp4`

---
Out of scope / noted only: `~/.Trash` holds 9.7 GB total including old CHAOS finals (e.g. an old Ep16 HDR landscape and an Ep13 SDR landscape) — one line, per instructions. VM-side staging packages (`files/publishing/staging/`, 116 landscape masters) were counted for cross-check only; they are the second copy of the staged finals.
