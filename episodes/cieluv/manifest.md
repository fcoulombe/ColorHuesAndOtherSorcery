# What is CIELUV? — manifest (Ep121)

Produced Dec 30, 2026, end to end in the Dec 29–30, 2026 pipeline
pattern (CIELAB pilot machinery mirrored). Color Spaces and Models
atlas, position 2 of 14 (Ep120–133); previous Ep120 CIELAB, next
Ep122 OKLab.

- **Narration:** 530 words total (beats 139 / 175 / 110 / 106),
  counted on the NARR strings in panels.py — inside the 450–530
  target band, under the 660 hard cap. 24 sentences (6 / 7 / 5 / 6).
- **Takes:** Rueful Umbrella, audio-umbrella/beat1–4.mp3
  (55.48 / 73.68 / 41.76 / 41.92 s raw). ASR timings (faster-whisper
  small, Mac): speech ends 59.870 / 79.478 / 44.935 / 45.022 s fitted;
  TAIL_PAD {1: 0.32, 2: 0.14, 3: 0.29} patched identically into
  panels.py, build_umbrella.py, make_clips.py.
- **Finals:** plain 232.11 s; with-intro 242.10 s;
  with-intro-outro **249.13 s** landscape (≤ 300 s gate, 50.9 s
  headroom), portrait with-intro-outro 249.13 s. 8 mov_text subtitle
  tracks embedded in both joined finals (EN default + ES/FR/IT/PA/
  PT-BR/PT-PT/ZH). HEADERS = panels.TITLES in build_umbrella.py
  (verified in source). Cards: intro/outro hue 37.4 (section scheme
  v2, position 2) — outro log confirmed "cieluv: hue 37.4".
- **Claims audit:** 13 anchored claims in source.md, all checked
  against the commissioned fact spine (ISO/CIE 11664-5 family):
  shared identical L*, u′/v′ formulas, UCS diagram as projective
  rescaling of xy, factor 13 = ΔL* 1 per 1/13 step, straight additive
  mixture lines in u′v′ + the constant-L* caveat (stated in beat 2,
  recalled in beat 4), Judd-type translation adaptation vs Lab's
  von Kries-style ratio, ΔE*uv Euclidean (CIE76), self-luminous
  recommendation (displays/TV/lighting), CIEUVW 1964 predecessor,
  OKLab 2020 handoff. 0 imprecise, 0 dropped. Two narration-colour
  hedges flagged in source.md ("meant to match", "too much to
  trust"). No episode above 133 referenced; OKLab named, not numbered.
- **Frame verification:** frames read at intro (6.5 s), mid-beat 1/2/3/4,
  both sides of the beat 1→2 and 2→3 joins, and the outro. Three
  layout defects found in the first build and fixed with two
  re-renders: (1) _chip drew its panel box at alpha 0, blacking out
  beat 3's sample plot — chip now early-returns at alpha ≤ 0 and the
  ratio chip moved clear of the samples; (2) beat 1's u′v′ hue ring
  was mis-scaled (most points clipped, white label on the scene
  title) — re-centred on the ring centroid, all 24 computed points
  now visible around the white; (3) beat 2's amber light sat under
  the header pill and two labels kissed the formula chips — diagram
  rescaled and labels nudged. Final frames re-read clean: headlines
  clear of the header pill, no planning language, Title Case
  headlines, American "color" throughout.
- **Flags:** the D65→D50 u′v′ shift in beat 3 is genuinely small
  (~0.02 in u′v′); it is drawn at true scale, so the paired dots sit
  ~20 px apart — accurate, and the bottom band states the point.
  Beat 2's locus draw-in runs over the first ~6 s of the beat
  (narration-length pacing), by design.
