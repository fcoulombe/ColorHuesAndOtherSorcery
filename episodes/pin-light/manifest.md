# Ep144 — What is Pin Light?

Blend Modes atlas, episode 11 of 25 (sections.json order). Produced in the
Blend Modes production wave, Dec 30, 2026.

- **Narration:** 439 words, 4 beats, Rueful Umbrella
  (`vd2_somber_umbrella`), ATEMPO 0.92.
- **Claims audit:** `source.md` — Frame audit (landscape, 8 frames at beat starts +1.0 s/+3.4 s): header pills correct on all four beats; seam diagram (Darken below, Lighten above the 50 percent seam), the min/max formula panel and the full-plate selection demo match the narration; beat-4 chips correctly place the mode in Photoshop only, absent from the web spec and the PDF list. First build failed on a per-channel mask bug in beat 3's gold overlay; fixed to a per-pixel mask, smoke-tested, rebuilt — audit clean.
- **Cards:** hue_for("pin-light") = 1.3°; title-only cards; intro hue
  == outro hue.
- **Build:** Mac `build_all.py pin-light`, exit 0 (pin-light run,
  Dec 30, 2026). Landscape 202.933 s, portrait
  203.033 s — under the 5:00 gate. 8 subtitle tracks.
- **Frame audit:** beat starts +1.0 s / +3.4 s checked across all four
  beats: header pills correct and clear by +3.4 s; computed panels match
  the narration.
- **Package:** `files/publishing/staging/blend-modes-section/ep144-pin-light/`
  (master + thumbnail + description + 16 subtitle files).

## Flags

- TAIL_PAD 0.35 placeholder in panels/build (wave fleet standard; fitted
  timings pending if a re-cut is ever ordered).
