# What is OKLCH? — production manifest

Episode 123 (Color Spaces and Models atlas, Ep120–133; position 4 of
the section). Produced Dec 30, 2026 in the Dec 29–30 pipeline pattern,
mirroring the cielab pilot's machinery file for file.

## Narration
- 510 words total (beats 129 / 133 / 126 / 122), verified by counting
  the panels.py NARR strings BEFORE recording — inside the 450–530
  target, under the 660 hard cap.
- Sentence counts [7, 7, 7, 7] in all 8 languages (make_subtitles.py
  asserts; ASR timings on the Mac confirmed 7 sentences per beat).
- Rueful Umbrella takes in audio-umbrella/: 794,468 / 815,972 /
  820,580 / 801,380 bytes, all > 10 KB.
- TAIL_PAD {1: 0.29, 2: 0.27, 3: 0.36} computed from ASR-measured
  tails (fitted tails 0.457 / 0.478 / 0.391 s; pad = clamp(0.75 −
  tail, 0, 0.6); beat 4 = 0), patched identically into panels.py,
  build_umbrella.py and make_clips.py (MD5-verified on the Mac).

## Claims audit (source.md, written before recording)
All narration claims sit on the verified fact spine and were checked
against the two primary sources (Ottosson's OKLab post; W3C CSS
Color 4): polar definition C = √(a² + b²), h = atan2(b, a); CSS
oklch() ranges (L 0–1/%, C ≲ 0.4 for displayable colors); powerless
hue at C = 0 written as none; irregular sRGB gamut volume with
hue/lightness-dependent peak chroma (yellow high, blue low); CSS
Color 4 gamut mapping (hold L and h, binary-search C to within
ΔEOK 0.02 of the clipped result) vs naive RGB clipping; Munsell
1905 hand-off. Audit result: no claim exceeded the spine; the ΔEOK
0.02 constant and per-hue numeric maxima were withheld from
narration and are shown computed on screen instead. On-screen
values are all computed in make_clips.py from the real transforms
(hero color OKLCH 0.58 / 0.209 / 266°; mapping example 0.65 / 0.24 /
150° → C 0.18 at the strict boundary, CSS-mapped per the spec
algorithm; clipped readout L 0.67 / h 144° computed).

## Cards
Intro/outro cards generated on the VM; outro log prints hue 312.4
(section anchor 259.9° + 3 × golden angle 137.508° = position 4
nominal 312.4°) — intro == outro hue, title only, no episode number.

## Build
Mac build under /tmp/chaos-build-lock (make_clips.py run explicitly,
then build_all.py oklch): OK, exit 0. A first build was frame-audited
and rebuilt once after five make_clips.py fixes (see Flags).
Finals (with-intro-outro): landscape 231.767 s, portrait 231.833 s —
under the 300 s gate. 8 mov_text subtitle tracks in each final
(English default + ES/FR/IT/PA/PT-BR/PT-PT/ZH). Exactly one plain
cut per orientation in out/. HEADERS == panels.TITLES by
construction (build_umbrella.py sets HEADERS = panels.TITLES;
verified). Finals and subtitles copied back to this folder;
clips/ remains on the Mac only (regenerable via make_clips.py).

## Frame audit (landscape final; start / mid-beat / mid-transition /
end + portrait spot frame)
- Intro card: hue-rotated CHAOS card, correct.
- Beat starts: header pills show the four beat titles exactly;
  in-clip headlines are gated clear of the pill for the first 3.0 s
  of each beat (HDR_CLEAR = 3.0); no planning language anywhere;
  American "color" throughout; Title Case headlines.
- First-pass defects found and fixed in the rebuild: beat-1 "+b
  yellow" axis label grazed by the header pill (plane moved down);
  beat-3 promise label sat behind the pill (now gated) and the
  reality label sat off-frame at y 764 (circle rescaled, label at
  y 686, on-frame); beat-4 "C 0.24 — outside" label was struck
  through by the gamut boundary (moved above the point); beat-4
  mapping panel's JND line overflowed the panel and the frame edge
  (split into two lines, now inside the panel).
- Known tight stack (accepted): in beat 3 the gated promise line
  sits directly under the beat headline; both lines are fully
  legible in the re-audit frames.
- Portrait spot frame: persistent beat title, burned caption chunk
  matches the spoken sentence, chips inside the frame.

## Package
files/publishing/staging/color-spaces-section/ep123-oklch/ —
oklch-landscape.mp4 (copy of the with-intro-outro landscape final),
thumbnail.png (frame at 6.5 s, 1280×720), description.txt (chapters
per chapters.md; Previous/Next links are VIDEO_ID placeholders for
the publishing side), subtitles/ with all 16 files: the 8 plain
SRTs plus 8 studio SRTs derived at packaging by shifting every
timestamp +10.000 s, each byte-verified against its plain source
(same cue count; first cue exactly +10.000 s).

## Flags
1. build_umbrella.py output names follow the cielab machinery
   (oklch-episode-landscape.mp4 / oklch-episode-portrait-native.mp4),
   not the literal "oklch-plain.mp4" names in the commission text:
   join_umbrella.py discovers plain cuts by the -landscape.mp4 /
   -portrait-native.mp4 suffixes, so the cielab names are the ones
   the join accepts. HEADERS = panels.TITLES as specified.
2. The first scp of the episode folder to the Mac broke mid-transfer
   twice (broken pipe); the folder was delivered as a tarball and
   byte-verified on extraction instead. No data lost.
3. VM /tmp is a 512 MB tmpfs that was 100% full during the pull-back
   (a 451 MB tool-output file from other work); finals were pulled
   through ~/workspace instead. One truncated partial extraction was
   discarded and re-pulled clean; final byte counts match the Mac.
4. Nothing was uploaded to YouTube; staging only, per commission.
