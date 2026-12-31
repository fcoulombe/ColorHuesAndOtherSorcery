# Ep135 — What is Darken?

Blend Modes atlas, episode 2 of 25 (sections.json order). Second episode of the
wave-1 production run, Dec 30, 2026.

- **Narration:** 403 words (standard ~450 target; under the cap), 4 beats,
  Rueful Umbrella (`vd2_somber_umbrella`), ATEMPO 0.92.
- **Claims audit:** `source.md` — W3C Compositing L1 §10.1.5 verified directly
  (B(Cb, Cs) = min(Cb, Cs) per channel); Adobe's own description quoted
  verbatim; Darken listed by Adobe among the 32-bit-capable modes.
- **Cards:** hue_for("blend-modes", 2) = 203.7°; title-only cards; intro hue
  == outro hue.
- **Build:** Mac `build_all.py darken`, exit 0 (blend1d run, Dec 30, 2026).
  Landscape 184.600 s, portrait 184.633 s — under the 5:00 gate. 8 subtitle
  tracks (7 by design would be wrong here: all 8 present).
- **Frame audit:** beat starts +1.0 s / +3.4 s checked: header pills correct
  and clear by +3.4 s; red/cyan minimum example shows the correct per-channel
  verdicts; encoding-curves panel clean.
- **Package:** `files/publishing/staging/blend-modes-section/ep135-darken/`
  (master + thumbnail + description + 16 subtitle files).

## Flags

- TAIL_PAD 0.35 placeholder in panels/build (same as the wave-1 fleet
  standard; fitted timings pending if a re-cut is ever ordered).
