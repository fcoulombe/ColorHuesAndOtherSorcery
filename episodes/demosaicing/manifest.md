# What is Demosaicing? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into `out/`.

Created Dec 30, 2026 (owner: "Keep producing what you haven't
produced"). **Episode 53** in the 172-episode order, Cameras section.
Card hue: Cameras position 2, hue scheme v2 nominal 327.0°.

## SOURCE / SCRIPT note
Narration authored Dec 30, 2026 to the length standard; facts and
hedges anchored in source.md (Bayer patent sampling geometry
US 3,971,065; bilinear and gradient/edge-directed interpolation as
the textbook baselines; canonical failure modes — false color,
zipper effect, moiré — named without quantification; no named
modern algorithms). Narration total **456 words**
(beat counts 98 / 108 / 131 / 119 by panels.NARR split).
Recorded Dec 30, 2026 (Rueful Umbrella, build-tools/umbrella_record.py).
Raw takes: 37.96 / 42.96 / 55.12 / 45.92 s; fitted (atempo 0.92):
41.26 / 46.70 / 59.91 / 49.91 s. Timings: make_timings.py,
faster-whisper **small** model on the Mac (~/chaos-whisper-venv).
TAIL_PAD {1: 0.09, 2: 0.24, 3: 0.05} — ASR fitted tails measured
0.61 / 0.46 / 0.65 s, pads bring every join to ~0.70 s; beat 4 last,
no pad. Segments (built): 41.40 / 46.96 / 59.97 / 50.01 s.

## VISUALS note
Every demonstration is COMPUTED in numpy/PIL from the episode's
photographic plates — no image-generated diagrams, no faked
results. make_clips.py implements true RGGB Bayer sampling,
per-channel bilinear demosaicing, and a gradient-corrected /
edge-directed demosaicing (Hamilton-Adams-style green + color-
difference red/blue), and renders their real outputs:
- Beat 1: the computed foliage mosaic full-frame; a zoomed patch
  with one red site's measured value (R = 253 landscape), its
  missing channels as "?" slots, green neighbours on four sides
  and blue on the diagonals outlined; a 3×3 neighbourhood diagram
  with real measured values.
- Beat 2: bilinear reconstruction computed step by step on the
  patch (the four green neighbours' real values averaged, then
  the four diagonal blues); full-frame original vs bilinear;
  channel sharpness scored honestly — fine-detail correlation
  against the original on the shown crop: Green 0.66, Red 0.51
  (landscape; an absolute-error metric was rejected at proof
  stage because it did not support the claim on these plates).
- Beat 3: the facade crop where bilinear's chroma error is
  strongest (searched computationally), magnified — real false
  color fringing — beside the edge-directed render of the same
  crop; a generated fine diagonal stripe pattern pushed through
  Bayer + bilinear produces real moiré, and the same pattern
  pre-blurred (simulated optical low-pass filter) shows it
  reduced. A/B labels state the simulation honestly.
- Beat 4: the same foliage mosaic rendered by both algorithms
  at a 200% crop (visibly different, both computed), closing on
  the full finished photograph and the raw mosaic.
Plates: plates/foliage.jpg + plates/facade.jpg, reused
byte-identical from episodes/mitchell-filtering/plates/
(md5 977d408bc43c4305cbf18d4dc9cd6ee9 /
0f1b4279a82214320eeed45a0b9fe8f7; reuse notes in plates/).
Frame audit Dec 30, 2026: beat starts, sentence mids and joins
viewed in both orientations; three layout collisions found at
proof/final audit (beat-3 A/B headline over chips, beat-3
portrait moiré second panel off-frame, beat-4 S4 headline
stacking) were fixed at the source and the episode rebuilt
before packaging. Header gating: no clip headline under the
build's header pill in the first ~3 s of any beat (landscape);
portrait titles persist per the Nov 28, 2026 pattern.

## FINALS (Dec 30, 2026, Mac build, JOIN DONE — rebuilt after
## the layout fixes; these are the current finals)
- out/demosaicing-episode-landscape-with-intro-outro.mp4 —
  215.20 s, 8 subtitle tracks, stereo 48 kHz,
  md5 627708f9df83ae39a358f5d2275c6520 (Mac final, byte-identical
  in files/out/ and in the staging package).
- out/demosaicing-episode-portrait-native-with-intro-outro.mp4 —
  215.23 s, 8 subtitle tracks, stereo 48 kHz,
  md5 10d81b9d1009913f586704210b793538.
- Plains: 198.18 s landscape / 198.23 s portrait. Exactly one
  plain per orientation in out/.
- Cards: nominal hue 327.0° (Cameras position 2, v2); measured
  on the rendered cards: intro 354.8° / outro 354.8° (matched;
  +27.8° sting offset). Title only, no episode number.
- Subtitles: en 60 / fr 52 / es 50 / it 50 / pt-br 47 / pt-pt 48 /
  zh 37 / pa 44 cues; first cue at the opening in all 8 languages;
  embedded EN track verified against the script.
- Chapters in chapters.md.
- Staging package: publishing/staging/cameras-section/
  ep53-demosaicing/ (master, thumbnail at 6.5 s, description
  with Ep52 ← / Ep54 → chains in the no-link placeholder form —
  both neighbours unstaged — and all 16 SRTs: the 8 plain-cut
  files plus 8 studio files; the 7 derived studio files use the
  +10.000 s shift, a method first proven to reproduce
  demosaicing.en.studio.srt byte-for-byte).
- NOT uploaded anywhere; staging only, per commission.

## BUILD-QUEUE note
The Mac build lock was found stale on Dec 30, 2026 (the
bayer-filter build had finished without releasing it) and was
removed; the demosaicing and camera-raw builds then overlapped
briefly in separate episode folders before serializing. No
shared files were touched by either.
