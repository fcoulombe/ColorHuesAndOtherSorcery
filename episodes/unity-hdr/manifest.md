# What is HDR in Unity? — production manifest

Episode 169 (Color in Software appendix, Ep159–172; position 11 of
the section). Authored Dec 30, 2026 in the appendix production wave,
mirroring the dissolve machinery file for file. VM-side authoring
only: no recording, no build, no push yet.

## Narration
- 498 words total (beats 125 / 115 / 126 / 132), verified BEFORE
  recording — inside the 450–510 target band for this episode,
  under the 660 hard cap.
- Sentence counts [7, 8, 5, 6] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: NOT yet recorded — audio/ and
  audio-umbrella/ carry silent placeholder MP3s only.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py (the wave
  convention; to be measured post-record).

## Claims audit (source.md, written before recording)
HDRP enables HDR output in Player settings ("Use display in HDR
mode"; current versions expose Allow + Use HDR Display Output);
URP via "Allow HDR Display Output"; HDR output requires the Linear
color space; HDR tonemapping is anchored in nits (Paper White,
minimum, maximum brightness — detected from the display or set
manually); modes Neutral (BT.2390 range reduction by default) and
ACES (presets targeting 1000/2000/4000-nit displays); in HDR mode
unlit/UI brightness follows Paper White; HDR rendering itself
(float buffers, values past 1, bloom) is Unity's long-standing
camera HDR. All anchored to Unity's HDRP "High Dynamic Range
(HDR) Output" docs + URP HDR Output docs per the prep sheet.
On-screen demos are computed in make_clips.py: the float gradient
and its past-1 bloom (beat 1), Neutral-style / ACES-style curves
labeled schematic (beat 2), the log-scale nit-anchor diagram with
ACES preset chips (beat 3), and the three-display negotiation
cards with UI at paper white (beat 4). No fake screenshots.

## Cards
Intro/outro cards generated on the Mac build; hue 142.1 (position
11) — intro == outro hue, title only, no episode number.

## Build
Pending: recording, timings, Mac build and packaging all outstanding.
Build/package pending.

## Flags
- None for this episode. The stub.md in this folder carries the
  stale setup-pass numbering (Ep158) — superseded by this manifest,
  per the prep sheet's records note.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 226.833 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep169-unity-hdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
