# Color Science series — video build tools

Working scripts and assets used by Muse to build the series intro sting and
the "What's a Color Model" episode. Copied here Nov 25, 2026 at François's
request so they can be found later (they originally lived in /tmp on the VM).

## Scripts
- `build_sting_landscape.py` — renders the 144 frames of the landscape sting
  (1280x720) from `../cover-page-image.png`: tile reveal, slow zoom, title fade.
- `build_sting_portrait.py` — same for portrait (720x1280): full-frame darkened
  cover background, sharp cover top, stacked title in the lower half.
- `dub_track_v1.py` — first melodica dub track (superseded, too clean).
- `dub_track_v2.py` — current track: 68 BPM, heavy sub bass, one-drop drums,
  feedback dotted-eighth echo, tape saturation. Writes the 14 s WAV.
- `portrait_native_frames.py` — renders the native portrait episode frames
  (720x1280): header, clip card, per-chapter programmatic diagrams
  (ch1-6.png) and caption files (ch1-6.ass) timed to the narration.

## Audio
- `dub-intro-v1.wav` / `dub-intro-v2.wav` — full 14 s tracks. The sting uses
  the first 6 s, faded out.

## Assembly (ffmpeg, run on the VM)
Sting: frames at 24 fps + dub trimmed to 6 s (fade in/out), libx264/aac.
Portrait native episode: each chapter = static frame (looped) + the chapter's
landscape segment scaled to 672x378 overlaid at (24,158) + its .ass captions;
segments concatenated; portrait sting prepended for the with-intro version.

Episode outputs live in `../episode/` in the goal files on the VM.
