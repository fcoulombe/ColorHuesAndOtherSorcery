# Ep139 — What is Lighten?

Blend Modes atlas, episode 6 of 25 (sections.json order). Produced in the
Blend Modes production wave, Dec 30, 2026.

- **Narration:** 391 words, 4 beats, Rueful Umbrella
  (`vd2_somber_umbrella`), ATEMPO 0.92.
- **Claims audit:** `source.md` — W3C Compositing and Blending Level 1 §10.1.6 verified directly (B = max(Cb, Cs) per channel); Adobe's description verified; Lighten is on Adobe's 32-bit-capable list; the red/cyan worked example is computed in the build.
- **Cards:** hue_for("lighten") = 33.7°; title-only cards; intro hue
  == outro hue.
- **Build:** Mac `build_all.py lighten`, exit 0 (lighten run,
  Dec 30, 2026). Landscape 184.167 s, portrait
  184.233 s — under the 5:00 gate. 8 subtitle tracks.
- **Frame audit:** beat starts +1.0 s / +3.4 s checked across all four
  beats: header pills correct and clear by +3.4 s; computed panels match
  the narration.
- **Package:** `files/publishing/staging/blend-modes-section/ep139-lighten/`
  (master + thumbnail + description + 16 subtitle files).

## Flags

- TAIL_PAD 0.35 placeholder in panels/build (wave fleet standard; fitted
  timings pending if a re-cut is ever ordered).
