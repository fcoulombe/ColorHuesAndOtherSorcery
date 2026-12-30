# What is Trilinear Filtering? — manifest

Episode 100, Filtering section (Ep97–101). Production inputs
prepared under the Dec 21, 2026 prep-only pipeline: script.md,
narration (audio-umbrella/beat1–4.mp3, Rueful Umbrella), timings
(faster-whisper small, Dec 23, 2026 via the retry driver),
subtitles (all tracks, Dec 23, 2026), and beat clips rendered on
the VM by the retry driver (beats 1, 3, 4 verified Dec 23, 2026;
beat 2 completed by the fix below). No final build — François
builds finals on his Mac.

## Dec 23, 2026 — beat-2 clip bug fix (make_clips.py lines 428–429)

The retry driver's beat-2 renders failed twice (17:11 and 17:12
EST) with `IndexError: image index out of range` at
`LEVELS[3].getpixel((150, 110))`, and the step's 3 attempts were
spent, so the clip was rendered by hand after the fix.

Root cause: the shared test texture TEX is 256×256 and each mip
level halves, so LEVELS[3] is 32×32 and LEVELS[4] is 16×16. The
sample coordinates were written at base-texture scale — (150, 110)
for level 3, and (75, 55) for level 4, which only halves once
instead of dividing by 8 and 16. Both calls were out of range
(the level-4 call would have failed next).

Fix: each level is now sampled at the same relative position —
the intended base-texture point (150, 110) scaled into that
level's own dimensions:

    c3 = LEVELS[3].getpixel((150 * LEVELS[3].width // TEX.width,
                             110 * LEVELS[3].height // TEX.height))
    c4 = LEVELS[4].getpixel((150 * LEVELS[4].width // TEX.width,
                             110 * LEVELS[4].height // TEX.height))

i.e. (18, 13) in level 3 and (9, 6) in level 4. A grep of the
whole file found no other getpixel calls — these two were the
only instances of the pattern.

Verification: beat2 rendered serially in 120-frame chunks
(chunk_render.py pattern, 2,284 frames), encoded with the
driver's ffmpeg settings. clips/beat2.mp4 = 76.133 s (expected
76.043 s from seg_dur / beat-2 narration at atempo 0.92; the
+0.09 s is the standard +2-frame pad), full decode clean.
Frame check at t=45 s: both level panels, the sample-point
dots, "Level 3.6", the 60% marker and the blend bar all display.
Note: the bar renders a uniform grey — at the marked sample
point the texture's 1-pixel checkerboard has fully averaged out
by level 3, so both levels genuinely sample (132, 132, 131)
there; that is the texture's true content at that point, not a
rendering defect.

Mac pushes (byte-verified, bytes_written = VM size):
make_clips.py (21,765 B) and clips/beat2.mp4 (476,665 B) to
/Users/fcoulombe/src/ColorScienceBook/episodes/trilinear-filtering/.
With this, all four beat clips exist and are verified; the
episode is build-ready.
