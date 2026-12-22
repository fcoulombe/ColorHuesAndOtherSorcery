# Cross-reference audit — COLOR-FIRST PASS (Dec 21, 2026)

**Scope.** Every `files/episodes/*/script.md` was scanned for spoken
episode numbers (number words and digits), "next / previous / last
episode", "episodes ago / back", "next-but-one", "coming up" and
section-order claims ("closes the section", "later in the series").
Only the quoted narration (the beat text that is actually spoken)
is audited here; production-note headers are covered in the
appendix. **Alpha (Ep22) is EXCLUDED** — it is handled by a separate
agent (its two stale numbers were already ruled on by the owner:
Porter-Duff "Sixty" → Twenty-Four, premultiplied "Sixty-One" →
Twenty-Five under this order).

**Method.** 108 spoken candidate lines were extracted and each was
checked by hand against the color-first order in
`build-tools/sections.json` (Alpha Compositing 22–27 · Color in
Software 28–33 · Paint 34–39 · Measurement 40–44 · Image Codecs
45–51 · Video Codecs 52–57 · Screens 58–66 · Projectors 67–70 ·
Light and Perception 71–79 · Optics and Lenses 80–87 · Cameras
88–93; Episodes 1–21 and 94–108 unmoved). "Recorded" = an
`audio-umbrella/beatN.mp3` take for that beat exists on the VM at
audit time. **Nothing in this audit was edited** — it is a report
for the owner's rulings, per the standing rule that narration is
never silently rewritten.

## Headline

- **28 spoken lines are false under the color-first order.**
- **All 28 are in narration that is already recorded** (28
  recorded / 0 unrecorded). Every fix below is therefore a splice
  or re-record decision, not a draft edit.
- 18 of the 28 were correct under the pre-pass (Screens-first)
  map and were broken BY this pass. 6 were already stale before
  this pass (draft-era numbers from the 101-episode map that the
  Dec 21 passes never repaired). 4 are older standing flags whose
  correct values change again under this order.
- The other 80 candidate lines check out: within-section
  predecessor/successor references whose relative positions did
  not change, references to the unmoved episodes (1–21, 94–108),
  and the Anti-Aliasing section's "Episode ninety-nine"
  references (Aliasing is still Ep99 — the owner's Dec 21, 2026
  fix survives this pass intact).

## A — Broken BY the color-first pass (18 lines, all recorded)

| Ep | Episode | Beat | Spoken line (abridged) | Claim | Correct under color-first |
|----|---------|------|------------------------|-------|---------------------------|
| 66 | Display Calibration | 1 | "The profile gets its own episode later in the series." | ICC Profiles episode comes later | It is now EARLIER: Ep33 (ICC Profiles) precedes Ep66 |
| 74 | Diffraction | 4 | "Episode fifty-four, on the F number, will strike that bargain in numbers." | F-Number is Ep54 | F-Number is Ep90 |
| 75 | Interference | 3 | "Episode thirty-six left a problem on the table: every bare glass surface reflects about four percent…" | Reflection is Ep36 | Reflection is Ep72 |
| 76 | Polarization | 2 | "Go back to Episode thirty-six's Fresnel bookkeeping…" | Reflection is Ep36 | Reflection is Ep72 |
| 84 | Lens Aberration | 4 | "…which is the answer Episode 46 was promised." (the crown/flint pairing) | Concave Lens is Ep46 | Concave Lens is Ep82 |
| 85 | Lens Coating | 4 | "Episode 48's negotiations against aberration are settled by adding elements…" | Lens Aberration is Ep48 | Lens Aberration is Ep84 |
| 86 | Aspheric Lens | 1 | "Episode 48 left a defect with no alibi." | Lens Aberration is Ep48 | Lens Aberration is Ep84 |
| 86 | Aspheric Lens | 2 | "Spend that freedom on Episode 48's defect…" | Lens Aberration is Ep48 | Lens Aberration is Ep84 |
| 86 | Aspheric Lens | 2 | "…other errors on Episode 48's list as well…" | Lens Aberration is Ep48 | Lens Aberration is Ep84 |
| 87 | Zoom Lens | 1 | "Episode 47 gave the lens a fixed identity: one focal length…" | Focal Length is Ep47 | Focal Length is Ep83 |
| 87 | Zoom Lens | 1 | "…exactly as Episode 47's partnership with the sensor says it must." | Focal Length is Ep47 | Focal Length is Ep83 |
| 87 | Zoom Lens | 4 | "…each taxed by reflection until Episode 49's coatings made surfaces cheap…" | Lens Coating is Ep49 | Lens Coating is Ep85 |
| 87 | Zoom Lens | 4 | "…each adding its aberrations to Episode 48's negotiation…" | Lens Aberration is Ep48 | Lens Aberration is Ep84 |
| 88 | Exposure | 2 | "Episode fifty-four will spend a whole visit on it." (depth of field) | F-Number is Ep54 | F-Number is Ep90 |
| 90 | F-Number | 4 | "…the second wall arrives: diffraction, Episode thirty-eight's tax." | Diffraction is Ep38 | Diffraction is Ep74 |
| 90 | F-Number | 4 | "Every surface reflects its few percent — Episode thirty-six's four percent…" | Reflection is Ep36 | Reflection is Ep72 |
| 90 | F-Number | 4 | "…which Episode thirty-nine's coatings fight down toward one…" | Interference (thin-film coatings) is Ep39 | Interference is Ep75 |
| 38 | RYB | 4 | "…the process colors got their modern names — cyan, magenta, yellow — and Episode 84's system took the trade." | CMYK is Ep84 | CMYK is Ep35 |

## B — Already stale before this pass (6 lines, all recorded)

Draft-era numbers (101-episode map) that the Dec 21, 2026 passes
moved without repairing the narration; the Screens chain recorded
them as-is. The color-first correct values are new again.

| Ep | Episode | Beat | Spoken line (abridged) | Claim | Correct under color-first |
|----|---------|------|------------------------|-------|---------------------------|
| 62 | QLED | 2 | "…the Mini L E D backlight from Episode twenty-nine…" | LCD and Mini LED is Ep29 | Ep61 |
| 62 | QLED | 2 | "…the same liquid crystal panel Episode twenty-nine described…" | LCD and Mini LED is Ep29 | Ep61 |
| 62 | QLED | 4 | "…exactly as Episode twenty-nine left them." | LCD and Mini LED is Ep29 | Ep61 |
| 63 | OLED | 1 | "…the two things Episode twenty-nine's L C D needed." | LCD and Mini LED is Ep29 | Ep61 |
| 63 | OLED | 3 | "That was the disentanglement Episode thirty parked: Q L E D spends its dots…" | QLED is Ep30 | Ep62 |
| 64 | Plasma | 2 | "…the D L P projector, back in episode twenty-four, builds its shades the same way…" | DLP is Ep24 | Ep68 |

## C — Older standing flags, correct values under this order (4 lines, all recorded)

| Ep | Episode | Beat | Line / claim | Status under color-first |
|----|---------|------|--------------|--------------------------|
| 58 | Display Fundamentals | 3 | "…so the next episode goes deep on projectors." | Still false (flagged Dec 21, 2026 in the 04:56 EST split). The next episode (59) goes deep on SCREENS; Projectors open at Ep67. |
| 58 | Display Fundamentals | 4 | "…the next-but-one episode goes deep on screens." | Still false. Screens is the NEXT episode (59); next-but-one is CRT (60). |
| 50 | OpenEXR | 4 | Closing handoff: "The instinct behind the next episode is older than all of it. Years before Open E X R, the Radiance picture format was already sharing one exponent across three channels. Remember that shape…" — frames the RGBM encoding story as the NEXT episode | RGBM is now the PREVIOUS episode (Ep49); the next episode is BC6H (Ep51). Was already wrong pre-pass (RGBM 74 preceded OpenEXR 75); unchanged in kind. |
| 31 | Blender | 1 | "…built on Open Color I O: the library from two episodes ago ships inside it…" | OCIO (Ep28) is THREE episodes before Blender (Ep31). Was already wrong pre-pass (64 → 67); the pass does not change the distance. Correct wording: "three episodes ago". |

## D — Noted, not broken (1 line)

- **Ep24 Porter-Duff, beat 4:** "…it is the family's bridge to
  additive blending — the whole subject of the next episode."
  The next episode is Premultiplied Alpha (Ep25) in both the old
  and new maps (the same beat later names premultiplied alpha as
  "the next episode" correctly). A pre-existing looseness in the
  draft, untouched by this pass; listed so the record is complete.

## E — Verified still true (80 lines, summary)

- All "last / previous / next episode" references INSIDE a section
  whose internal order did not change (Alpha→Software→Paint→
  Measurement→Codecs→Screens→Projectors→Light→Optics→Cameras
  internal chains), e.g. CRT → "the next episode turns … to the
  flat panels" (LCD and Mini LED, Ep61) ✓; Plasma → MicroLED ✓;
  3LCD → LCoS ✓; Scattering → Absorption ✓; the whole Filtering /
  Anti-Aliasing / Convolution chain (Ep94–108, unmoved) ✓.
- Every reference to Episodes 1–21 (e.g. "Episode Eight" in
  Premultiplied Alpha and Linear vs Gamma Blending; "Episode
  Seven" in LUT; "Episode Ten" in HDR; "Episode six" in
  Contrast) and to Episodes 94–108 — targets unmoved ✓.
- Relative-distance lines whose distance is unchanged: Linear vs
  Gamma Blending's "Six episodes ago, alpha was a spare channel"
  (Ep22 → Ep27, same span as 58 → 63) ✓; Kubelka-Munk's "paint
  began, six episodes ago" (Ep34 → Ep39) ✓; MicroLED's "O L E D
  made two episodes ago" (Ep63 → Ep65) ✓; Polarization's "five
  episodes back" to the section head (Ep71 → Ep76) ✓; Bilateral
  Filter's "three episodes ago" (Gaussian Blur, Ep105) ✓.
- Section-shape claims that survive: MicroLED → Display
  Calibration handoff ("closes Screens" family) ✓; LCoS closes
  Projectors and hands to Light and Perception (now Ep71) ✓;
  Rainbow closes Light and Perception (now at Ep79) ✓; Bilateral
  Filter closes the series at Ep108 ✓.

## Appendix — script.md production-note headers (not spoken)

Many `script.md` files carry a production-note header asserting
the numbering of an older map as current (e.g. Display
Fundamentals: "# Episode 36 — Display Fundamentals … this is
Episode 36 of 40"; BC6H: "# Episode 23 … Episode 23 of 40"; the
Dec 21, 2026 fleet scripts: "Episode 26 of the series (Screens
section, Episodes 22–30…)"). These lines are not narration and
were not counted above, but they are stale as current-state
assertions under the color-first order and will mislead any
future pass that trusts them. A header-refresh sweep is
recommended as fleet maintenance; it is outside this audit's
report-only scope.

*Audit produced by the color-first renumber pass, Dec 21, 2026.
No script, narration or subtitle text was edited by this pass.*
