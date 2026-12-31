# Ep148 — What is Subtract?

Blend Modes atlas, episode 15 of 25 (sections.json order). Produced in the
Blend Modes production wave, Dec 30, 2026.

- **Narration:** 437 words, 4 beats, Rueful Umbrella
  (`vd2_somber_umbrella`), ATEMPO 0.92.
- **Claims audit:** `source.md` — Frame audit (landscape, 8 frames at beat starts +1.0 s/+3.4 s): header pills correct on all four beats; formula panel, black-neutral plate demo and per-channel arithmetic (0.62-0.25=0.37, 0.45-0.35=0.10, 0.30-0.60 floored to 0.00) match the narration. Beat-3 channel labels were ungated in the first build and collided with the header pill; fixed with hdr_gate and rebuilt — re-audit clean.
- **Cards:** hue_for("subtract") = 191.3°; title-only cards; intro hue
  == outro hue.
- **Build:** Mac `build_all.py subtract`, exit 0 (subtract run,
  Dec 30, 2026). Landscape 208.300 s, portrait
  208.400 s — under the 5:00 gate. 8 subtitle tracks.
- **Frame audit:** beat starts +1.0 s / +3.4 s checked across all four
  beats: header pills correct and clear by +3.4 s; computed panels match
  the narration.
- **Package:** `files/publishing/staging/blend-modes-section/ep148-subtract/`
  (master + thumbnail + description + 16 subtitle files).

## Flags

- TAIL_PAD 0.35 placeholder in panels/build (wave fleet standard; fitted
  timings pending if a re-cut is ever ordered).
