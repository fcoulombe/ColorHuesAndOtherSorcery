# Blend Modes Atlas (Ep134–158) — Wave Prep Sheet: Ep134–138 (Dec 30, 2026)

Commission: owner, Dec 30, 2026, 10:44 EST — "Keep producing what you
haven't produced." Wave 3 of the unproduced census plan
(`unproduced-census-plan-2026-12-30.md` §3/§6). Section: Blend Modes,
anchor hue 66.2°, episodes resolved through `build-tools/sections.json`.

## Relaunch inventory — what the first crew left (died ~18:15 EST, no checkpoint)

The first crew got further than "prep" before dying: it DRAFTED AND
AUDITED the first five episodes. Recovered intact, adopted as-is:

- `episodes/dissolve/script.md` + `source.md` (Ep134)
- `episodes/darken/script.md` + `source.md` (Ep135)
- `episodes/color-burn/script.md` + `source.md` (Ep136)
- `episodes/linear-burn/script.md` + `source.md` (Ep137)
- `episodes/darker-color/script.md` + `source.md` (Ep138)

Nothing else: no prep sheet (this file is it), no panels/clips/takes,
no commits. The five setup-only stubs (multiply/screen/overlay/
soft-light/hard-light, Ep154–158) are untouched since Dec 23, 2026.
The other 15 episodes (Ep139–153) still have no folder and no draft.

## Length gate — narration word counts, verified BEFORE recording

Narration only (the quoted beat texts in script.md), counted Dec 30,
2026. Standard target ~450 w; complex ~530; hard cap ~660.

| Ep | Slug | Words | Per-beat | Gate |
|---|---|---|---|---|
| 134 | dissolve | 461 | 102/104/110/145 | ✓ (atlas opener; section framing rides in beat 1) |
| 135 | darken | 403 | 81/107/98/117 | ✓ |
| 136 | color-burn | 410 | 74/112/103/121 | ✓ |
| 137 | linear-burn | 392 | 77/95/104/116 | ✓ |
| 138 | darker-color | 429 | 91/109/103/126 | ✓ |

All five are 4-beat entries on the atlas template: (1) formula;
(2) neutral element; (3) darkens/lightens/both; (4) separable or
non-separable; (5) where editors expose it; (6) linear/HDR behaviour.
At the series' measured pace (~2.3–2.4 words/s fitted) all five land
at roughly 2:55–3:30 built — comfortably under the 5:00 ceiling.
**No split or trim proposals. No overrides needed.**

## Claims audits — complete for all five, BEFORE recording

Each episode's `source.md` carries the full audit record (checked
Dec 30, 2026). Spines:

- **Ep134 Dissolve** — no blend function exists: absent from the W3C
  Compositing and Blending L1 `mix-blend-mode` grammar and from the
  PDF set; mechanism anchored to Adobe's Photoshop blending-mode
  descriptions (random per-pixel replacement weighted by opacity).
  32-bit availability confirmed on Adobe's current list. Withheld:
  Photoshop's internal dither-pattern construction; any per-channel
  claim (selection is per-PIXEL, all channels together — visuals
  must implement exactly that).
- **Ep135 Darken** — W3C §10.1.5 verbatim: B(Cb, Cs) = min(Cb, Cs),
  separable. Third-color example derived and fixed for the demo
  (red (0.85, 0.15, 0.15) over cyan (0.15, 0.85, 0.85) → (0.15,
  0.15, 0.15)). Neutral white derived. Encoding invariance derived
  (min commutes with monotonic transfer functions).
- **Ep136 Color Burn** — W3C §10.1.8 verbatim with both pins
  (Cb == 1 checked first; Cs == 0 → 0). "Invert, divide, invert" is
  the spec formula read as operations. Dodge-mirror identity derived
  (Burn = Dodge on inverted layers). Unit-interval dependence is
  the HDR story; Color Burn is absent from Adobe's 32-bit list,
  consistently. Withheld: the pure-white-backdrop corner of the
  Cb == 1 pin (demo plates avoid it so narration and pixels agree).
- **Ep137 Linear Burn** — B = Cb + Cs − 1. NOT in W3C or PDF;
  Photoshop-lineage. Anchor level stated honestly in source.md:
  Adobe documents behaviour + neutral (white); the closed form is
  implementation consensus (Wikipedia blend-modes reference).
  Darker-than-Multiply identity derived: ab − (a + b − 1) =
  (1 − a)(1 − b) ≥ 0. Linear Dodge = Plus callback to Ep29 verified
  against Ep29's produced script.
- **Ep138 Darker Color** — Adobe's definition quoted: comparison by
  the TOTAL of all channel values (unweighted sum), winner kept
  entire. NOT the W3C Lum() helper (0.3/0.59/0.11) — the two must
  not be conflated; the Lum-weighted machinery belongs to
  Ep150–153. Worked example fixed for the demo (blue total 1.00
  beats gray total 1.20 while brighter in blue). Working-space
  verdict-flip derived with a checkable √-encoding example.

**Audit note (not an owner ruling item):** Photoshop's 32-bit
availability for Darker Color is documented inconsistently (current
Adobe page omits it; a Photoshop 10.0-era help text includes it).
The episode makes NO 32-bit claim for this mode; beat 4 teaches the
working-space dependence instead. Recorded in Ep138's source.md.

**Standing trap, later in the wave:** Soft Light (Ep157) has
competing published formulas (Photoshop vs Pegtop vs SVG/W3C) — its
prep will settle the choice against primary sources before any
recording, and if the choice changes what the episode teaches it
goes to the owner as a ruling item while the wave continues.

## Chain map (Previous/Next, per sections.json order)

Ep133 YCoCg (staged) → **134 Dissolve** (script's beat 1 opens the
atlas; no Previous-episode dependence) → 135 Darken (beat 4 hands
to Color Burn by name) → 136 Color Burn (beat 4 hands to Linear
Burn) → 137 Linear Burn (beat 4 hands to Darker Color) → 138
Darker Color (beat 4 hands to Lighten, Ep139) → 139 Lighten …
138's closing line already names Ep139; Ep139's script must open
from it ("the mirror shelf"). Ep134's beat 3 cites Ep28 Screen-Door
by number — verified current (Ep28 = screen-door-transparency in
sections.json).

## Visual plan (all five)

Per the census: computed per-pixel blend demonstrations over a
photographic plate (cinematic-plate standard), formula drawn as a
flat construction. One shared plate pair across the five (a colour
backdrop plate + a colour top-layer plate with alpha variation) so
the atlas reads as one shelf; each episode computes its own mode
per-pixel in numpy from the SAME inputs, so cross-episode
comparisons (Darken vs Darker Color; Color Burn vs Linear Burn vs
Multiply-later) are pixel-honest. Demo value pairs are the audited
ones fixed in each source.md. Dissolve implements per-pixel
selection with a fixed seed (reproducible), probability = top
alpha — never per-channel.

## Production order

134 → 135 → 136 → 137 → 138 in this prep block, then prep for
139–143, 144–148, 149–153, and finally 154–158 (the five
survey-derived modes land last, where the owner appended them; the
Dec 20, 2026 Ep26 survey draft is their source material). Per
episode: panels → record (Rueful Umbrella, whole beats) → ASR
timings → clips → Mac build from the clone (`build_all.py <slug>`,
build lock) → frame audit → package (master + thumbnail +
description + all 16 subtitle files) in
`files/publishing/staging/blend-modes-section/`. New source pushed
to GitHub via the SSH deploy-key route in the same run. Staging is
the parent's call when the section's packages are complete.

---

## Wave 2 — Ep139–143 (Lighten, Color Dodge, Lighter Color, Vivid Light, Linear Light)

Authored Dec 30, 2026, while wave 1 was in Mac builds. All five
scripts claims-audited BEFORE recording; narration word counts
verified against the gate:

| Ep | Slug | Words (per beat) | Gate |
|----|------|------------------|------|
| 139 | lighten | 391 (74/106/95/116) | ✓ |
| 140 | color-dodge | 434 (79/127/104/124) | ✓ |
| 141 | lighter-color | 429 (91/103/103/132) | ✓ |
| 142 | vivid-light | 385 (87/118/83/97) | ✓ |
| 143 | linear-light | 362 (68/87/97/110) | ✓ |

Audit anchors (all read directly Dec 30, 2026):
- W3C Compositing & Blending L1 §10.1.6 Lighten = max(Cb, Cs);
  §10.1.7 Color Dodge with the spec's pin order (Cb == 0 checked
  FIRST, then Cs == 1) — Ep140's narration states the order
  explicitly ("white, over any backdrop but black"; "a black
  backdrop is checked first"), and its visuals must respect it.
- Adobe descriptions for Lighten / Color Dodge / Lighter Color /
  Vivid Light (contrast framing) / Linear Light (brightness
  framing) — the same Adobe page audited for wave 1.
- Vivid Light = Burn(Cb, 2Cs) below 0.5, Dodge(Cb, 2(Cs−0.5))
  above (implementation consensus; Adobe documents behaviour —
  anchor level stated in source.md). Neutral 50% gray derived and
  checked from both halves. Extremes hedged in narration because
  the parents' pins reserve single points.
- Linear Light = LinearBurn/LinearDodge weld; beat 2's "same
  line" claim is the exact identity clamp(Cb + 2Cs − 1, 0, 1) on
  both halves — derived in source.md.
- Lighter Color: whole-colour by unweighted total (Adobe), mirror
  of Ep138 including the working-space flip example (reversed)
  and the SAME 32-bit documentation conflict — the episode makes
  NO 32-bit claim, mirroring Ep138's withholding. Not an owner
  ruling item (the episode does not need the claim).
- 32-bit claims made only where Adobe's current list supports
  them: Lighten YES (Ep139 beat 4); Color Dodge, Vivid Light,
  Linear Light NO (stated as absences, per the list).

Structure: Ep139 mirrors Ep135, Ep140 mirrors Ep136, Ep141 mirrors
Ep138 (same worked colour pair, reversed verdict), Ep142/143 are
the two gray-keyed welds. No splits, trims or overrides needed.
