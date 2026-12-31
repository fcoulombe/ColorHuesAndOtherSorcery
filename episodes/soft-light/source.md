# Source anchors — What is Soft Light? (Ep157)

Authored Dec 30, 2026 under the owner's commission of the same day
and the owner's ruling of the same day on the formula dispute
(doc-review/blend-modes-prep-2026-12-30.md, "OWNER RULING ITEM —
Ep157 Soft Light formula dispute"): the episode teaches the
dispute itself (option (c)) — three published forms, no single
canonical answer. Every load-bearing claim was audited against
primary sources BEFORE recording (checked Dec 30, 2026):

- **Form 1 — the specification answer (W3C Compositing and
  Blending Level 1, §10.1.10, verbatim-level; the formula is
  taken from ISO 32000, the PDF standard):** per channel, keyed
  to the SOURCE: Cs ≤ 0.5 → B(Cb, Cs) = Cb − (1 − 2Cs)·Cb·(1 − Cb);
  Cs > 0.5 → B(Cb, Cs) = Cb + (2Cs − 1)·(D(Cb) − Cb), where
  D(Cb) = ((16Cb − 12)Cb + 4)Cb for Cb ≤ 0.25 and √Cb for
  Cb > 0.25. This is what browsers implement. Beat 2 states both
  halves and the helper in exactly these terms, and
  make_clips.py's soft_light_w3c() implements the spec's
  boundary (Cs ≤ 0.5 takes the lower half). ✓
- **D(Cb) join (derived, exact, verified in build code):** at
  Cb = 0.25 the cubic gives ((16·0.25 − 12)·0.25 + 4)·0.25 = 0.5
  and √0.25 = 0.5 — the two pieces meet exactly at a quarter.
  check_shared_points() in make_clips.py reports the join gap
  (0.0 at float precision). ✓ → beat 2.
- **Form 2 — the Pegtop formula (published-form level):**
  B(Cb, Cs) = (1 − 2Cs)·Cb² + 2Cs·Cb, as published on the Pegtop
  site; one polynomial, smooth, with no seam and no helper. It
  is GIMP's default Soft Light and the form most shader
  libraries copy (prep sheet, owner ruling item). Beat 3 states
  it in exactly these terms; soft_light_pegtop() implements it.
  ✓
- **Shared anchors (derived, exact, verified in build code):**
  at Cs = 0 both forms give Cb² (W3C: Cb − Cb·(1 − Cb) = Cb²;
  Pegtop: Cb² + 0); at Cs = 0.5 both return Cb (W3C lower half:
  Cb − 0 = Cb, upper half: Cb + 0 = Cb; Pegtop: 0·Cb² + Cb).
  So 50% gray is the neutral element of BOTH published forms,
  and both darken below the seam and lighten above it
  (result − Cb carries the sign of 2Cs − 1 in each form).
  check_shared_points() verifies all four identities to float
  precision over a 401-point ramp. ✓ → beats 1 and 3.
- **Divergence above the seam (derived, exact):** at Cs = 1 the
  W3C form gives Cb + (D(Cb) − Cb) = D(Cb) — the square root of
  the backdrop for Cb > 0.25 — while Pegtop gives
  2Cb − Cb² = 1 − (1 − Cb)². Pegtop's landing is the brighter
  one in the highlights (e.g. Cb = 0.75: 0.9375 against
  √0.75 ≈ 0.8660; Cb = 0.5: 0.75 against ≈ 0.7071); the claim
  is stated for the highlights only, since at low Cb the order
  reverses (Cb = 0.1: Pegtop 0.19 against D ≈ 0.296).
  check_shared_points() verifies both Cs = 1 identities. ✓
  → beat 3.
- **Measured disagreement on the episode's own plates
  (computed, this run):** |W3C − Pegtop| over the shared
  backdrop/poster plates (plates/backdrop.png and the synthetic
  top layer, per-pixel, all channels): maximum 0.1093 of the
  scale, mean 0.0091. Beat 3's narration states this as "never
  differ by more than eleven percent of the scale and average
  under one percent apart", explicitly scoped to "this
  episode's own demo images". The figures are recomputed at
  import time in make_clips.py (DIFF_MAX / DIFF_MEAN) and the
  amplified difference view (×8) captions them from the same
  arrays. Over the full unit square the two forms' maximum
  difference is 0.109375, at Cs = 1, Cb = 0.125 — consistent
  with the plate figure. ✓ → beat 3.
- **Form 3 — Photoshop (behaviour / reverse-engineering level
  ONLY):** Adobe has never published Photoshop's Soft Light
  formula. Reverse-engineering reports (banked in the prep
  sheet's ruling item) find that it matches neither published
  form exactly, sits closest to a gamma-style variant, and
  shows a slope discontinuity at Cs = 0.5 that both published
  forms avoid. Beat 4 states exactly this and nothing stronger;
  the visuals plot only the two published forms and annotate
  the kink as reported, never as a plotted Photoshop curve. ✓
- **Separable:** both published forms are per-channel formulas
  in the spec's separable set (§10.1); no whole-color helper is
  involved. ✓ → beat 4.
- **Editor exposure:** the W3C form is the browser/CSS and PDF
  answer (beat 2); the Pegtop form is GIMP's default and the
  shader-library form (beat 3); Photoshop exposes the mode
  under its own unpublished implementation (beat 4). No claim
  is made about which form any other named editor uses. ✓
- **32-bit (absence, stated as absence):** Adobe's current
  32-bit mode list (quoted in Ep134's source.md) is: Normal,
  Dissolve, Darken, Multiply, Lighten, Linear Dodge (Add),
  Difference, Hue, Saturation, Color, Luminosity. Soft Light
  is NOT on it. Beat 4 paraphrases the list by its landmarks
  and states the absence; it does not quote the list as
  exhaustive wording. ✓ → beat 4.
- **HDR (derivation, marked as derivation):** both published
  forms are assembled from old-range pieces — the square root
  and the cubic in D(Cb), the squared term in Pegtop — designed
  on the unit interval. The arithmetic still computes past 1
  (the HDR demo in the visuals applies the W3C form to a ×12
  backdrop literally), but the gentle-weld reading — darken
  below middle gray, lighten above it, neutral at 0.5 — is a
  0–1 design; no spec text defines Soft Light's behaviour
  outside [0, 1]. The same derivation-level pattern the atlas
  applied at Ep137/Ep143/Ep156. ✓ → beat 4.
- **Withheld:** Photoshop's actual formula, in any form
  stronger than the behaviour-level report above (no candidate
  closed form, no gamma exponent, no kink magnitude is stated);
  any claim that one published form is "the" Soft Light (the
  owner's ruling makes the dispute the subject); any per-editor
  formula attribution beyond browsers/PDF (W3C form), GIMP and
  shader libraries (Pegtop form), and Photoshop (unpublished);
  any claim about Soft Light in 32-bit Photoshop beyond the
  documented absence; any HDR behaviour claim beyond the
  derivation-level reading.
