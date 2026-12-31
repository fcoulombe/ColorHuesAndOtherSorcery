# What is a Scene-Referred Color Space? — production manifest

Episode 160 (Color in Software appendix, Ep159–172; position 2 of
the section). Produced Dec 30, 2026 in the appendix wave,
mirroring the dissolve machinery file for file.

## Narration
- 464 words total (beats 127 / 111 / 109 / 117), verified BEFORE
  recording — at the ~450-word standard target, under the 660
  hard cap.
- Sentence counts [6, 6, 6, 6] in all 8 languages
  (make_subtitles.py asserts per beat).
- script.md reproduces panels.py's NARR exactly, beat by beat
  (programmatic diff verified Dec 30, 2026 — see the completion
  report; spoken forms in script.md / panels.NARR, DISPLAY forms
  in panels.DISPLAY).
- Rueful Umbrella takes: pending (not yet recorded).
- TAIL_PAD {1: 0.35, 2: 0.35, 3: 0.35} placeholders, identical in
  panels.py, build_umbrella.py and make_clips.py.

## Claims audit (source.md, written before recording)
Scene-referred values are proportional to the scene's light —
linear and unbounded, no fixed ceiling (never "infinite");
display-referred values are the bounded 0-to-1 other kind, look
already baked, the sRGB photograph as everyday specimen; working
scene-referred makes the math behave (doubling, exposure as one
multiply, compositing and grading headroom, values above one as
information, rendering once at the end); ACEScg and scRGB are
the already-met scene-referred spaces; ACES2065-1 is the ACES
family's archival scene-referred encoding, holding the scene
itself, not a rendering; every appendix tool keeps its work
scene-referred, licensing Ep161's single shared diagram.
Withheld, notably: spectral-precision claims, any camera-native
scene-referred claim (none is made), AP0 primaries and any
specific space's primaries / white point / numeric range beyond
the schematic ladder, and any OpenColorIO substance beyond the
scene_linear role label.
On-screen demos are computed in make_clips.py: a lamp / window /
sun brightness ladder at ratios 1 / 10 / 1000 mapped into
unbounded linear values, doubling as the light doubles (beat 1),
the same scene squeezed into a 0..1 box by a computed tone curve
beside a computed hard clip (beat 2), two lamp renders added as
real pixel arrays and exposure as one multiply over the ladder
(beat 3), and a family portrait placing ACEScg, scRGB,
ACES2065-1 and the OCIO scene_linear role inside the
scene-referred tent with the sRGB photograph outside it
(beat 4).

## Cards
Pending. Intro/outro cards generated on the Mac build; hue 344.6
(golden-angle walk from the 207.1 section anchor, position 2) —
intro == outro hue, title only, no episode number.

## Build
Pending — VM-side authoring only in this pass; no narration
recorded, no build run, nothing pushed.

## Frame audit
Pending (after build).

## Package
Pending (after build).

## Flags
- One flagged phrasing, narration untouched (owner's call before
  recording): beat 4's "the working spaces carry the scene
  linear role" is looser than the OCIO model the spine anchors —
  scene_linear is a single role a configuration assigns to its
  scene-linear working space, not a label working spaces
  collectively carry. The teaching point is supported; the
  plural wording is the flag. Full note in source.md.
- No other flags. All other spine claims are supported at the
  level stated in source.md; nothing invented beyond the
  audited prep sheet. (The prep sheet's Ep160 spine makes no
  camera-native claim, and neither does the narration.)

## Build result (Dec 30, 2026, appendix wave)
- Mac build OK (build_all.py, clone working tree, ffmpeg-full).
- Final master: 217.533 s (under the 5:00 hard gate), exactly 8
  subtitle streams muxed.
- Staging package: files/publishing/staging/color-in-software-section/
  ep160-scene-referred-color-space/ — master + thumbnail + description + all 16
  subtitle files; the 8 studio files byte-verified against a
  +10.000 s shift of the plain set (English matches the episode's
  own en.studio.srt).
- Frame audit: intro card (title + section hue), every beat at
  +1.0/+3.4 s, outro — clean.
