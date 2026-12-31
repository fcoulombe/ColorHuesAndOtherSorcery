# What is HDR in Unreal Engine? — production manifest

Episode 167 (Color in Software appendix, Ep159–172; position 9 of
the section). Produced Dec 30, 2026 in the appendix wave,
mirroring the dissolve machinery file for file.

## Narration
- 490 words total (beats 137 / 110 / 131 / 112), verified BEFORE
  recording — under the 660 hard cap.
- Sentence counts [5, 6, 6, 6] in all 8 languages
  (make_subtitles.py asserts per beat).
- Rueful Umbrella takes: pending (not yet recorded) — audio/
  carries silent placeholder MP3s only; no audio-umbrella/
  takes yet.
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
Spine: Epic's High Dynamic Range Display Output documentation
plus the Unreal Engine 4.15 release notes, carried from the
produced Unreal Engine source episode. The HDR output controls
are console variables — `r.HDR.EnableHDROutput` (the HDR output
switch), `r.HDR.Display.OutputDevice` (the output device
setting) and `r.HDR.Display.ColorGamut` (the color gamut
setting) — named in words in the narration, with the literal
names carried on screen. Game User Settings clamp the requested
HDR choice to the closest match the connected display supports.
In February 2017, 4.15 replaced the old tone mapper with a
filmic tone mapper matching ACES, with routes prepared for HDR
displays at 1000 and 2000 nits; the scene stays linear and
unclipped, presentable per screen. The output device offers two
encodings: ST 2084 (PQ transfer function, Rec. 2020 primaries,
absolute — each code value a fixed amount of light) and scRGB
(linear floating point, cited by topic from the swapchain
episode, not by number). The user interface rides at reference
white on HDR screens; NO specific nit value is claimed for the
UI / reference white. Withheld, notably: platform /
exclusive-fullscreen implementation detail (forum-grade, not
doc-grade), per-value output-device / gamut enumeration tables
beyond the two encodings named, and any claim about how a
specific game or console enables the settings by default.
On-screen demos are computed in make_clips.py: the 2017 filmic
path with its two HDR exit ramps beside the SDR exit (beat 1),
the three HDR setting cards beside a display-capability chip
with the Game User Settings clamp landing on the closest
supported value (beat 2), both output encodings computed on one
brightness ramp — the real ST 2084 PQ rational function against
scRGB's straight linear float line (beat 3), and the same float
scene presented three ways — SDR monitor, 1000-nit TV,
2000-nit TV — with the UI bar held at reference white while the
highlights climb (beat 4).

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 227.1
(position 9) — intro == outro hue, title only, no episode
number.

## Build
Pending — VM-side authoring only in this pass; no narration
recorded, no build run, nothing pushed.

## Frame audit
Pending (after build).

## Package
Pending (after build).

## Flags
- No claims flagged for this episode. Spine claims all
  supported at the level stated in source.md; nothing invented
  beyond the audited prep sheet.
- The stub.md in this folder carries the stale setup-pass
  numbering (Ep156) — superseded by this manifest (Ep167).
- Technical note, not a claim: panels.split_sentences() on the
  DISPLAY text splits beat 3 at the abbreviation period in
  "Rec. 2020" (7 fragments); make_subtitles.py rejoins that
  fragment so its English and translation tables match the
  panels.NARR sentence counts [5, 6, 6, 6]. panels.py's own
  sentence_windows() still returns the 7 DISPLAY fragments for
  beat 3 — worth checking when timings are made post-record.

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 215.400 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep167-unreal-engine-hdr/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
