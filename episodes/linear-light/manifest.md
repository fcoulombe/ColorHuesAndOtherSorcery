# Ep143 — What is Linear Light?

Blend Modes atlas, episode 10 of 25 (sections.json order). Produced in the
Blend Modes production wave, Dec 30, 2026.

- **Narration:** 362 words, 4 beats, Rueful Umbrella
  (`vd2_somber_umbrella`), ATEMPO 0.92.
- **Claims audit:** `source.md` — Weld construction from Linear Burn and Linear Dodge (Add); Adobe's brightness description quoted verbatim; the single-line identity (both halves equal clamp(Cb + 2Cs − 1, 0, 1)) verified numerically in the build code; not on Adobe's 32-bit list.
- **Cards:** hue_for("linear-light") = 223.8°; title-only cards; intro hue
  == outro hue.
- **Build:** Mac `build_all.py linear-light`, exit 0 (linear-light run,
  Dec 30, 2026). Landscape 167.333 s, portrait
  167.333 s — under the 5:00 gate. 8 subtitle tracks.
- **Frame audit:** beat starts +1.0 s / +3.4 s checked across all four
  beats: header pills correct and clear by +3.4 s; computed panels match
  the narration.
- **Package:** `files/publishing/staging/blend-modes-section/ep143-linear-light/`
  (master + thumbnail + description + 16 subtitle files).

## Flags

- TAIL_PAD 0.35 placeholder in panels/build (wave fleet standard; fitted
  timings pending if a re-cut is ever ordered).
