# What is ACEScg? — claims anchors (source.md)

Audited Dec 30, 2026, before recording, against the ACES documentation
and SMPTE ST 2065-1 / the ACEScg specification. Material mined from
the produced (displaced) ACES episode, episodes/aces/, was reused
only where it agrees with this spine.

- **ACES definition.** The Academy Color Encoding System, from the
  Academy of Motion Picture Arts and Sciences: an open,
  manufacturer-neutral, scene-referred system — values proportional
  to light in the scene, not to display brightness. Narration beat 1
  matches. ✓ (ACES documentation, "What is ACES".)
- **ACES2065-1.** The interchange/archive encoding, standardized as
  SMPTE ST 2065-1; AP0 primaries, linear, carried as half-float
  OpenEXR. Narration: "the interchange and archive encoding … travels
  as half-float OpenEXR files." ✓
- **AP0 primaries (shown on screen, exact).** R (0.73470, 0.26530),
  G (0.00000, 1.00000), B (0.00010, −0.07700) — imaginary primaries
  whose triangle encloses the entire visible locus, so no visible
  color needs a negative value. Narration states the imaginary /
  enclosing property without speaking the coordinates; the diagram
  draws the triangle from these exact values. ✓ (ST 2065-1.)
- **ACES white (shown on screen, exact).** Approximately D60:
  (0.32168, 0.33767). Narration: "Its white sits near D60." ✓
- **AP1 primaries (shown on screen, exact).** R (0.713, 0.293),
  G (0.165, 0.830), B (0.128, 0.044) — a smaller triangle closer to
  real displays; ACEScg is the AP1 working space for CGI rendering
  and compositing, linear and scene-referred. Narration beat 2/3
  matches; coordinates are on screen. ✓ (ACEScg specification.)
- **Linear math.** Rendering/compositing operations (adding lights,
  blurring, mixing) behave correctly in linear; AP1 keeps them
  well-behaved where AP0's extreme primaries can produce odd
  results. Narration hedges to "can make some of those operations
  produce odd results." ✓
- **Grading siblings.** ACEScc: AP1, pure log. ACEScct: AP1, log
  with a linear toe below 0.0078125. Narration beat 3 matches,
  including the spoken toe value. ✓
- **Working rule.** Archive/exchange in ACES2065-1, render/composite
  in ACEScg, grade in ACEScct — stated verbatim in beat 3. ✓
- **AP0 ↔ AP1 conversion.** A matrix change of primaries with the
  same white; lossless round trip. Relabeling without converting is
  a classic pipeline error (same triplet, different colors).
  Narration beat 4 matches. ✓
- **Unbounded float.** Values above 1.0 are normal for bright scene
  elements; a perfectly reflecting diffuser in the reference
  illumination maps to 1.0; no clipping ceiling by design.
  Narration beat 4 uses exactly this framing. ✓
- **Cross-references.** Previous Ep130 ProPhoto RGB (stills'
  keep-everything answer); Next Ep132 scRGB (scene-linear HDR
  working format from the Windows/DirectX world). No reference to
  any episode above 133, and no promise of any ACES appendix
  episode — the displaced ACES episode's placement is the owner's
  open call and is not settled here.
- **Withheld:** no 0.18-gray anchor claim (the spine's safer framing
  — diffuser at 1.0 — is used instead); no ACES version-history
  claims (Emmy, ACES 2.0) — that material belongs to the displaced
  episode and is not needed here.
