# What is SDR in DaVinci Resolve? — production manifest

Episode 162 (Color in Software appendix, Ep159–172; position 4 of
the section). Authored Dec 30, 2026 in the appendix wave,
mirroring the dissolve / working-color-space machinery file for
file. This episode is the SDR half of the produced source episode
episodes/davinci-resolve-color; beats 1–2 inherited substantially,
beat 4's close arc inherited, beat 3 re-scoped to the
input→timeline→output mapping discipline.

## Narration
- 515 words total (beats 131 / 125 / 126 / 133), verified BEFORE
  recording — inside the 480–530 target band for this episode,
  under the 660 hard cap.
- Sentence counts [6, 6, 6, 7] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded). audio/
  holds ~0.5 s silent placeholders only.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
Anchors carried from the produced source episode's source.md:
the DaVinci Resolve manual's Color Management chapter (RCM from
a single settings page; input / timeline / output color spaces),
the RCM processing chain (per-clip input tags read from metadata
and correctable by hand; conversion once into the timeline
space; the grade never baked to the output), DaVinci Wide Gamut
/ DaVinci Intermediate (Resolve 17, 2020; gamut larger than
cameras capture; log-style encoding), and ACES in Resolve,
kept to ONE sentence (Aces mode + the Color Space Transform
node sandwich) per the rework proposal §6 decision 4. The SDR
deliverable is a Rec. 709 screen. Withheld, notably: any Dolby
Vision or HDR10+ treatment and all HDR depth (the pair
episode's subject), the source episode's comparative gamut
claims, and any census of colorist practice. On-screen demos
are computed in make_clips.py and are schematic diagrams, not
fake app screenshots: the three-menu card diagram with values
flowing between cards (beat 1), the timeline strip whose
camera-tagged clips normalize into one timeline-space gradient
(beat 2), the input→timeline→output mapping table drawn as
labeled transform arrows (beat 3), and one timeline fanning
out to three screen cards with different output settings while
the timeline itself stays unchanged (beat 4).

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 259.6
(position 4) — intro == outro hue, title only, no episode
number.

## Build
Pending — VM-side authoring only in this pass; no narration
recorded, no build run, nothing pushed.

## Frame audit
Pending (after build).

## Package
Pending (after build).

## Flags
- None for this episode. Spine claims all supported at the
  level stated in source.md; the comparative gamut claims of
  the source episode were deliberately not carried over, and
  no claim in the script exceeds the carried anchors.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 244.333 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep162-davinci-resolve-sdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
