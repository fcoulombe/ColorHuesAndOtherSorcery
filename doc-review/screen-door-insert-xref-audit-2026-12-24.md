# Screen-Door Insert + Linear Reposition — Cross-Reference Audit (Dec 24, 2026)

**The changes (owner rulings, Color chat, Dec 24, 2026, 23:42 + 23:44 EST):**
(1) a new planned episode, *What is Screen-Door Transparency?* (slug
`screen-door-transparency`), is inserted in Alpha Compositing immediately after
Order-Independent Transparency — new Ep28; (2) *Linear vs Gamma Blending* is
REPOSITIONED within the section from its last slot to Ep25, immediately after
Porter-Duff. Final Alpha Compositing order: Alpha 22 · Painter's Algorithm 23 ·
Porter-Duff 24 · **Linear vs Gamma Blending 25** · **Premultiplied Alpha 26** ·
**Order-Independent Transparency 27** · **Screen-Door Transparency 28** ·
**Additive Blending 29** (section finale). Everything after Alpha shifts +1 for
the insert (the Linear move is inside the section and does not touch the tail):
Additive Blending 27→29, Color in Software 30–35, …, Bilateral Filter Ep114
closes the core, Color Spaces atlas 115–128, Blend Modes atlas 129–153. Series
total 153 episodes, 19 sections. SETUP ONLY — no drafting, narration or
production commissioned for the new episode; **nothing in this audit changes
any narration** — items are listed for the owner's rulings, in the same classes
as the Dec 24, 2026 OIT insert audit (doc-review/oit-insert-xref-audit-2026-12-24.md).

Method: every `script.md` under `files/episodes/` was scanned for spoken
episode-number mentions and positional claims ("next episode", "episodes ago",
"last episode"), and the four Alpha staging packages' `description.txt` files
were re-read. Findings verified against the scripts' actual text.

---

## 1. CARRIED FORWARD from the OIT audit §1 — the 26 mechanical citations shift +1 AGAIN

The OIT audit's §1 listed 26 spoken episode-number mentions in 16 recorded
episodes that the OIT insert had falsified. None has been re-recorded yet, so
the spoken text still carries the PRE-OIT values — and this insert moves every
cited target +1 a second time. Corrected values below are the values the
narration SHOULD say under the Dec 24, 2026 (153-episode) map. Citing
episodes' own numbers also shift +1 (all sit after the insert point).

| Citing episode (new Ep) | Spoken text (as recorded) | Target | Correct after OIT pass | Correct NOW |
|---|---|---|---|---|
| Aspheric Lenses (88) | "Episode Eighty-Four" | Lens Aberration | 85 | **86** |
| Diffraction (76) | "Episode Ninety-Four" | F-Number | 94 | **95** |
| Exposure (93) | "Episode Seventy-Four" | Diffraction | 75 | **76** |
| F-Number (95) | "Episode Seventy-Two" | Reflection | 73 | **74** |
| Interference (77) | "Episode Seventy-Five" | Interference (self) | 76 | **77** |
| Interference (77) | "Episode Eighty-Five" | Lens Coating | 86 | **87** |
| Lens Aberration (86) | "Episode Eighty-Two" | Concave Lens | 83 | **84** |
| Lens Aberration (86) | "Episode Eighty-Three" | Focal Length | 84 | **85** |
| Lens Coating (87) | "Episode Ninety-Four" | F-Number | 94 | **95** |
| MSAA (106) | "Episode One Hundred Two" | Aliasing | 103 | **104** |
| OLED (65) | "Episode Sixty-One" | LCD | 62 | **63** |
| Plasma (66) | "Episode Sixty-Two" | QLED | 63 | **64** |
| Polarization (78) | "Episode Seventy-Four" | Diffraction | 75 | **76** |
| Polarization (78) | "Episode Seventy-Five" | Interference | 76 | **77** |
| QLED (64) | "Episode Sixty-Eight" | DLP (in Projectors) | 69 | **70** |
| RYB (40) | "Episode Thirty-Five" | CMYK | 36 | **37** |
| Supersampling (105) | "Episode Ninety-Four" | F-Number | 94 | **95** |
| TAA (109) | "Episode Ninety-Four" | F-Number | 94 | **95** |
| Zoom Lens (89) | "Episode Eighty-Four" | Lens Aberration | 85 | **86** |

(The OIT audit's table carries the remaining rows of the 26 in full — beat
locations and the ×2/×3 multiplicities per episode; every one of them takes
the same +1 again, because every cited target sits at Ep29 or later in the
152-episode map. Class: mechanical renumber, same handling as before —
whole-beat re-record if and when the owner orders the batch.)

## 2. NEW mechanical items inside Alpha Compositing (number/count only, no interpretation)

a. **What is Alpha? (Ep22), beat 3:** "…coverage is the fraction of the pixel
   the shape covers. **Episode Twenty-Five** is devoted to the difference."
   Premultiplied Alpha is now **Ep26**.
   Corrected: "Episode Twenty-Six is devoted to the difference."

b. **Order-Independent Transparency (Ep27), beat 1:** "**Three episodes ago**,
   the painter's algorithm gave transparency its rule: draw far to near, and
   every new layer blends over the finished stack behind it." Painter's
   Algorithm is Ep23; OIT is now Ep27 — four back by the script's own
   difference arithmetic (the same convention the script itself used:
   26 − 23 = "three").
   Corrected: "Four episodes ago, the painter's algorithm gave transparency
   its rule…"

c. **Linear vs Gamma Blending (Ep25), beat 4:** "**Six episodes ago**, alpha
   was just the number that blends." Alpha is Ep22; Linear is now Ep25 —
   three back by the same arithmetic (28 − 22 = "six" when written).
   Corrected: "Three episodes ago, alpha was just the number that blends."

## 3. OWNER-RULING items — positional claims falsified by the insert and/or the Linear move (narration untouched)

a. **OIT's close — the headline item (created by the INSERT).**
   Order-Independent Transparency (Ep27), beat 4 close:
   > "And one blend family never needed the order at all: addition commutes —
   > swap the layers and the sum is the sum. **That is the next episode.**"
   The next episode is now **Screen-Door Transparency (Ep28)**; Additive
   Blending is Ep29. Same class as the Premultiplied close the OIT audit
   flagged — the sentence was written when Additive directly followed OIT.

b. **Linear's close (created by the REPOSITION).**
   Linear vs Gamma Blending (Ep25), beat 4 close:
   > "What runs this pipeline for a living is where the series goes next:
   > Color in Software — the color-managed tools of the trade, beginning with
   > the working color space."
   Written when Linear closed the Alpha section (Ep28 of 28). As Ep25 it is
   mid-section: the next episode is Premultiplied Alpha. The Color in Software
   section still follows the Alpha section (now at Ep30), but not "next" from
   here.

c. **Premultiplied on Linear (created by the REPOSITION).**
   Premultiplied Alpha (Ep26), beat 2:
   > "Episode Eight blamed fringes on blending in gamma space; fringes also
   > grow wherever straight-alpha images get filtered. Same symptom, different
   > cause — **the last episode of this section separates them.**"
   The separating episode (Linear vs Gamma Blending) is now Ep25 — the episode
   IMMEDIATELY BEFORE Premultiplied, and not the section's last episode
   (Additive, Ep29, is). Both halves of the positional claim are falsified.

d. **Premultiplied's close (carried from the OIT audit §2, still open).**
   Premultiplied Alpha (Ep26), beat 4 close:
   > "…It is exactly how additive effects, glows and flames, are stored inside
   > the same image as ordinary blending. **That is the next episode.**"
   The next episode is Order-Independent Transparency (Ep27); Additive is
   Ep29. Unchanged by tonight's pass, still awaiting a ruling.

e. **Additive's close (referent moved by BOTH changes).**
   Additive Blending (Ep29), beat 4 close:
   > "What that costs — and what the linear alternative looks like — is **the
   > last episode of this section**."
   Additive now IS the last episode of the section; the linear alternative
   (Linear vs Gamma Blending) is Ep25, four episodes earlier. The sentence's
   forward handoff no longer points anywhere.

f. **Additive on Premultiplied (loosened by the OIT insert, worsened tonight).**
   Additive Blending (Ep29), beat 3:
   > "And in a real pipeline it wears the form **the last episode built**. A
   > premultiplied pixel is already its own contribution: rgb times a, ready
   > to add."
   Premultiplied Alpha is now Ep26 — three episodes back. (The phrase was
   exact in the Dec 23 order, loosened by the OIT insert, and is plainly
   loose now.)

g. **Porter-Duff on Premultiplied (created by the REPOSITION).**
   Porter-Duff (Ep24), beat 4:
   > "That assumption has a name, and **it is the next episode: premultiplied
   > alpha**."
   The next episode is now Linear vs Gamma Blending (Ep25); Premultiplied
   Alpha is Ep26.

h. **Porter-Duff on Plus/Additive (loosened by the OIT insert, false tonight).**
   Porter-Duff (Ep24), beat 4:
   > "…the Plus operator, which **comes back two episodes from now** as a
   > whole episode of its own."
   Additive Blending is now Ep29 — five episode-steps from Ep24. (Exact in
   the Dec 23 order; the OIT insert already loosened it; tonight makes it
   unambiguously wrong.)

## 4. Concept leans checked (no positional claim — listed for completeness)

- **Linear (Ep25), beat 3** uses premultiplication one episode BEFORE its
  episode: "Premultiplication is pulled in too: multiply by alpha in gamma
  space and the stored color is wrong before blending starts — so premultiply
  in linear space, then encode." No forward/backward pointer is spoken; the
  concept simply arrives early under the new order. Owner's call whether that
  is acceptable sequencing.
- **OIT (Ep27), beat 3** uses "premultiplied color" descriptively
  ("accumulate the premultiplied color…") — unproblematic: Premultiplied
  Alpha (Ep26) still precedes OIT under the final order.
- **Premultiplied Alpha's script** makes no other forward claim on Linear
  beyond §3c.

## 5. Staged description.txt files (written metadata — corrected at restage, not tonight)

- `episodes/order-independent-transparency/out/ep26-order-independent-transparency/description.txt`:
  self "Episode 26" → **27**; Previous "Episode 25 — What is Premultiplied
  Alpha?" → **Episode 26** (title unchanged); Next "Episode 27 — What is
  Additive Blending?" → must point to **Episode 28 — Screen-Door
  Transparency** when that episode is produced and staged.
- `episodes/additive-blend-modes/out/ep26-additive-blend-modes/description.txt`:
  self "Episode 27" → **29**; Previous "Episode 26 — What is
  Order-Independent Transparency?" → must become **Episode 28 — Screen-Door
  Transparency** when staged; Next "Episode 28 — What is Linear vs Gamma
  Blending?" → **void** — Additive is now the section finale and Linear is
  Ep25 (the Next line becomes the series-continues line at restage).
- `episodes/linear-vs-gamma-blending/out/ep27-linear-vs-gamma-blending/description.txt`:
  self "Episode 28" → **25**; Previous "Episode 27 — What is Additive
  Blending?" (linking the DELETED upload TpTrwKTiNTs) → **Episode 24 — What
  is Porter-Duff?** at restage; Next "Series continues — Color in Software"
  → at restage becomes **Episode 26 — Premultiplied Alpha** (Linear is
  mid-section now).
- `episodes/premultiplied-alpha/out/ep25-premultiplied-alpha/description.txt`:
  self "Episode 25" → **26**; Previous "Episode 24 — What is Porter-Duff?"
  stays correct as written.

The four live staged uploads carry the same staleness in their on-YouTube
descriptions and intro cards (Linear B2xic6Rasas, Premultiplied HMTu1a-2Cdo,
OIT dLnVpP8juC8, Additive glX6x5gFUmE) — flagged for the publishing chat and
deliberately NOT re-done tonight: the owner re-reviews Alpha on Dec 25, 2026
and any restaging rides with his review verdicts.

## 6. Checked and NOT falsified

- OIT (Ep27), beat 4: "Episode Twenty-Four gave those twelve operators their
  algebra" — Porter-Duff is still Ep24. ✓
- Linear (Ep25), beat 1: "Episode Eight blamed the fringes on the blend
  itself" — Gamma is still Ep8. ✓
- Porter-Duff (Ep24): "the last two episodes kept circling it" — Alpha (22)
  and Painter's Algorithm (23), both upstream, unchanged. ✓
- Premultiplied's package Previous (Ep24 Porter-Duff) ✓, and its staged
  upload's Next → OIT stays correct under the final order (26 → 27). ✓
- Alpha (Ep22) and Painter's Algorithm (Ep23) scripts: no episode-number
  mentions beyond §2a. ✓

## 7. Carried pre-existing items (numbers updated to the 153-episode map)

- **Trilinear Filtering (now Ep102)**, beat 1, cites Bilinear Filtering as
  "Episode 95" — Bilinear is now **Ep100**. (Open since the color-first
  renumber; value updated at each pass.)
- **MSAA (now Ep106)** closing line promises FXAA next — Alpha-to-Coverage
  (Ep107) intervenes; FXAA is now Ep108.
- **Display Calibration (now Ep68)**, beat 1: "The profile gets its own
  episode later in the series" — ICC Profiles is now **Ep35**; the line's
  truth still rides on the pending ICC-home decision (the Color in Software
  rework's option B-after would make it literally true).
- **Production headers** (script.md lines 1–3) across the fleet still cite
  older maps (e.g. OIT's header reads "Episode 26 … Episodes 22–28",
  Linear's "Episode 63 … 108-episode map", Premultiplied's "Episode 61 …").
  Metadata class — logged, not rewritten, same as the OIT audit.

**No narration was changed by this pass.** All §2 items are mechanical;
all §3 items are the owner's to rule on, alongside the carried pile.
