# Diffraction (Ep36) — Trim Plan — Dec 26, 2026

Owner ruling (Color chat, Dec 26, 2026, 18:10 EST): "The diffraction
episode is way too long. You start talking about aperture but we have
an aperture episode in the cameras section. Trim this episode down."

## The problem

- Current final: 353.40 s (5:53) — over the 5:00 ceiling.
- Current narration: 800 words (B1 200 · B2 210 · B3 191 · B4 199).
- Target: narration ≤ 660 words, aim ~600; final under 5:00.

## Where aperture-as-camera-control lives in the series

Verified against `build-tools/sections.json` (169-episode order):
there is no episode slugged or titled "Aperture". Aperture as a camera
control is owned by the Cameras section (Ep53–61) — specifically
**"What is F-Number?" (Ep58, slug `f-number`)**, with "What is
Exposure?" (Ep56) as its companion. The f-number IS the aperture
control, and Diffraction's own beat 4 already pointed there ("Episode
Ninety-Three, on the F number" — a stale number from an old map;
F-Number is Ep58 in the current order). So: camera-control treatment
of aperture is cut from Diffraction; a single accurate pointer to the
F-Number episode stays.

## The distinction the trim honors

- STAYS — diffraction's core physics: waves spreading through an
  opening, the pinhole spread taking over, the Airy pattern, the
  grating, the diffraction limit as a wave phenomenon.
- GOES — aperture framed as a camera control: lens openings, the
  f-number, sensor pixels, stopping down, the photographer's rule of
  thumb, the aperture bargain. Plus plain redundancy.

## Sentence-level plan (narration words, spoken form)

### Beat 1 — Light Refuses to Travel in Perfectly Straight Lines: 200 → 167
- CUT S7 "Every aperture in every camera lives between those
  extremes." — camera framing of the extremes.
- CUT S8 "A lens opening is wide compared to a wavelength, so the
  spread is small — but it is never zero, and it is never free." —
  lens/camera framing.
- KEEP S0–S6 (rays fail → wave spreads → every point a source →
  diffraction named → doorway sliver → pinhole takes over) and S9,
  the thesis closer ("the tax the wave nature of light charges…").

### Beat 2 — The Pattern: Rings Around Every Point: 210 → 196
- S2: CUT the clause "— the shape every camera aperture actually is —"
  (camera framing inside a physics sentence; the sentence survives:
  "Send it through a round hole and the pattern is the most
  important shape in this section: …").
- CUT S6 "There is no sharper version hiding underneath." —
  redundant with the beat's own closer ("The disk is not a flaw in
  the lens; it is what a point of light looks like, once waves are
  honest.").
- Everything else is pattern physics and stays verbatim.

### Beat 3 — Gratings: Diffraction as a Sorting Machine: 191 → 164
- CUT S8 (final) "Keep the grating in mind: whenever this series
  needs to know exactly which wavelengths are present in a light,
  something like this is doing the knowing." — a forward-reference
  nicety; the beat already lands its point on S7 ("Diffraction sorts
  them on purpose, precisely, and measurement is built on it."),
  which becomes the closer.
- Everything else stays verbatim (grating physics, CD, spectrograph).

### Beat 4 — The Camera Pays: The Diffraction Limit: 199 → 77
Retitled **"The Diffraction Limit"** (panels TITLES + build_umbrella
HEADERS). The beat is rebuilt from its physics core only:
- CUT S0 (Airy disk painted on the sensor), S2 (disk grows with the
  F number), S3 (green light at f/16 arithmetic), S4 (photographer's
  rule of thumb), S6 (the aperture bargain — that IS the F-Number
  episode's content), S7 (the stale-numbered pointer; replaced).
- NEW narration (5 sentences, 77 words):
  1. "Two points whose disks overlap too much merge into one smudge,
     and no focus adjustment can separate them." (from old S1,
     de-lensed)
  2. "That is the diffraction limit — set by the wave itself, not by
     bad glass or bad focus."
  3. "What this does to a camera's aperture is the Cameras section's
     story — the F-Number episode strikes that bargain in numbers."
     (the pointer, kept accurate: names the episode and section, no
     episode number, so it cannot go stale; pointer, not content)
  4. "Nothing is out of focus; the light itself has spread."
     (old S5, verbatim)
  5. "Sharpness has a ceiling, and the ceiling is a wave."
     (old S9's closer, verbatim)

## Result

- Narration: 800 → **604 words** (167 + 196 + 164 + 77).
- Estimated final: speech scales 333.7 s → ~252 s; with pads, intro
  and outro cards the final lands ≈ 4:30–4:40 — under the 5:00
  ceiling with margin.
- All four beats change, so all four are re-recorded whole (Rueful
  Umbrella), timings re-derived by ASR, subtitles regenerated in all
  eight tracks (pt-BR ≠ pt-PT), and the changed beats' visuals are
  rebuilt against the new anchors in the same production pass
  (visual pass: doc-review scope of Dec 26, 2026 — wave-field
  aperture sequence, grating field, measurement sequence, new
  beat-4 disk-merge sequence).

## Cross-reference check

- The stale spoken citation "Episode Ninety-Three" (F-Number) is
  REMOVED, not renumbered — the replacement pointer carries no
  number. (This closes the F-Number citation flag the optics-split
  audit carried for this episode.)
- Beat 1 S0 "The last two episodes treated light as rays" is
  unchanged and remains fair (Refraction and Total Internal
  Reflection / Critical Angle precede in the section).
- Beat 2's "the most important shape in this section" and the
  1.22 λ/D relation are untouched; no claim in the surviving
  narration depends on any cut passage.
- No other episode's narration is touched; series order unchanged
  (169 episodes; Diffraction stays Ep36).
