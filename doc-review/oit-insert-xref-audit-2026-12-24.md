# Cross-reference audit — Order-Independent Transparency +1 tail shift (Dec 24, 2026)

Pass: owner ruling in the Color chat, Dec 24, 2026, 13:37 EST —
"After Premultiplied Alpha, before Additive Blending."
"What is Order-Independent Transparency?" (slug
`order-independent-transparency`) is inserted in Alpha Compositing
at Ep26, immediately after Premultiplied Alpha (Ep25). Everything
from old Ep26 onward shifts +1: Additive Blending 27, Linear vs
Gamma Blending 28, Color in Software 29–34, Paint 35–40,
Measurement 41–45, Image Codecs 46–52, Video Codecs 53–58,
Screens 59–67, Projectors 68–71, Light and Perception 72–80,
Optics and Lenses 81–88, Cameras 89–97, Filtering 98–102,
Anti-Aliasing 103–108, Convolution 109–113, Color Spaces atlas
114–127, Blend Modes atlas 128–152. Series total 152 episodes,
19 sections. SETUP ONLY.

Scope scanned: every `episodes/*/script.md` (spoken narration =
the quoted beat text; production headers treated separately,
§4), and the staged packages' `description.txt` files under
`publishing/staging/`. NO narration was changed by this audit.

Method note: because the whole tail shifts together, every
adjacency and every intra-tail distance is preserved. A spoken
reference is falsified by this insert only if (a) it cites an
episode NUMBER ≥ 26 (the cited number now points one episode
too early), or (b) it spans the insertion point positionally
(the two Alpha neighbours), or (c) it counts episodes across
the insertion point.

## 1. Spoken numbered citations falsified by this insert — 26 mentions in 16 episodes

Each line below was correct under the pre-insert map; the number
it speaks now names the wrong episode. Corrected text is
mechanical (the number, in the script's own spoken form, +1):

- **Aspheric Lens (now Ep87), beats 1–2:** "Episode 84" ×3 —
  Lens Aberration is now **Episode 85**.
- **Diffraction (now Ep75), beat 4:** "Episode Ninety-Three, on
  the F number" — F-Number is now **Episode Ninety-Four**.
- **Exposure (now Ep92), beat 2:** "Episode Ninety-Three will
  spend a whole visit on it" (F-Number) — now **Ninety-Four**.
- **F-Number (now Ep94), beat 4:** "diffraction, Episode
  Seventy-Four's tax" — Diffraction is now **Seventy-Five**;
  "Episode Seventy-Two's four percent" — Reflection is now
  **Seventy-Three**; "Episode Seventy-Five's coatings" —
  Interference (thin-film coatings) is now **Seventy-Six**.
- **Interference (now Ep76), beat 3:** "Episode Seventy-Two
  left a problem on the table" — Reflection is now
  **Seventy-Three**.
- **Lens Aberration (now Ep85), beat 4:** "the answer Episode
  82 was promised" — Concave Lens is now **Episode 83**.
- **Lens Coating (now Ep86), beat 4:** "Episode 84's
  negotiations against aberration" — Lens Aberration is now
  **Episode 85**.
- **MSAA (now Ep105), beat 3:** "the minified brick wall from
  Episode One Hundred Two" — Aliasing is now **One Hundred
  Three**.
- **OLED (now Ep64), beats 1–2:** "Episode Sixty-One's L C D"
  — LCD and Mini LED is now **Sixty-Two**; "the disentanglement
  Episode Sixty-Two parked" — QLED is now **Sixty-Three**.
- **Plasma (now Ep65), beat 2:** "the D L P projector, back in
  episode Sixty-Eight" — DLP is now **Sixty-Nine**.
- **Polarization (now Ep77), beat 2:** "Episode Seventy-Two's
  Fresnel bookkeeping" — Reflection is now **Seventy-Three**.
- **QLED (now Ep63), beat 2:** "Episode Sixty-One" ×3 (the
  Mini L E D backlight / the liquid crystal panel / "exactly as
  Episode Sixty-One left them") — LCD and Mini LED is now
  **Sixty-Two**.
- **RYB (now Ep39), beat 4:** "Episode 35's system took the
  trade" — CMYK is now **Episode 36**.
- **Supersampling (now Ep104), beat 3:** "the crawling from
  Episode One Hundred Two" — Aliasing is now **One Hundred
  Three**.
- **TAA (now Ep108), beat 1:** "the wagon-wheel effect from
  Episode One Hundred Two" — Aliasing is now **One Hundred
  Three**.
- **Zoom Lens (now Ep88), beats 1 and 4:** "Episode 83 gave
  the lens a fixed identity" and "Episode 83's partnership
  with the sensor" — Focal Length is now **Episode 84**;
  "Episode 85's coatings" — Lens Coating is now **Episode
  86**; "Episode 84's negotiation" — Lens Aberration is now
  **Episode 85**.

All 26 fixes are whole-number substitutions in single sentences;
per standing rules each would be a whole-beat re-record on the
owner's ruling. They join the narration ruling pile — nothing
was changed here.

## 2. Positional references at the insertion point

- **Premultiplied Alpha (Ep25), beat 4 close — FALSIFIED,
  owner's ruling needed (not mechanical):** "And the strangest
  premultiplied pixel — color with no occlusion at all — turns
  out to be a door. It is exactly how additive effects, glows
  and flames, are stored inside the same image as ordinary
  blending. **That is the next episode.**" The next episode is
  now Order-Independent Transparency; Additive Blending is two
  episodes away. The sentence's referent (additive storage) is
  unambiguous, so the handoff is false as recorded. This is the
  direct analogue of the MSAA/FXAA line the A2C insert created.
- **Linear vs Gamma Blending (now Ep28), beat 4:** "**Six
  episodes ago**, alpha was just the number that blends." The
  count spans the insert (Alpha Ep22 → this episode): under the
  script's inclusive counting it is now seven. Corrected text:
  "Seven episodes ago…". The same beat's close — "where the
  series goes next: Color in Software… beginning with the
  working color space" — stays TRUE (this episode still closes
  the section).
- **Additive Blending (now Ep27), beat 1:** opens on
  Porter-Duff ("Porter-Duff decided where a layer's paint
  survives…"). No positional or numbered claim is made —
  Premultiplied Alpha already sat between the two — so nothing
  is falsified; noted only because OIT now also intervenes.

## 3. Staged description files falsified (written, not spoken)

- `publishing/staging/alpha-section/ep26-additive-blend-modes/description.txt`:
  line 1 "Episode 26 of…" → **27**; the Next line "Next
  episode: Episode 27 — What is Linear vs Gamma Blending?" →
  **Episode 28**; the Previous line names Premultiplied Alpha
  (Ep25) — under the new order Additive's previous episode is
  Order-Independent Transparency (Ep26), so the chain line
  must be re-pointed when OIT is produced and staged.
- `publishing/staging/alpha-section/ep27-linear-vs-gamma-blending/description.txt`:
  line 1 "Episode 27 of…" → **28**; the Previous line
  "Previous episode: Episode 26 — What is Additive Blending?"
  → **Episode 27** (title and link unchanged).
- The live staged YouTube uploads of Additive Blending
  (TpTrwKTiNTs) and Linear vs Gamma Blending (bXv24zov0vg)
  carry the same numbers in their descriptions — flagged for
  the publishing chat; they are corrected with the card-fix
  rebuild + replacement pass (see
  doc-review/oit-insert-card-rebuild-list-2026-12-24.md), not
  in this pass.
- Ep22–Ep25 packages: self-numbers and Previous lines are all
  ≤ 25 and stay correct. (Ep25's package carries no Next line;
  its live chain is the publishing chat's.)

## 4. Pre-existing staleness — NOT created by this insert

- **Trilinear Filtering (now Ep101), beat 1:** "texel to
  texel, in **Episode 95**" — intended referent Bilinear
  Filtering. The number was already stale before this pass
  (Bilinear was Ep98 under the pre-insert map; "95" dates from
  the Dec 21, 2026 108-episode map). This insert moves the
  correct value 98 → **99**. Already in the owner's ruling
  pile. NOTE: the pass brief described Bilinear as moving
  "99→100"; `build-tools/sections.json` — the source of truth —
  gives 98→99, and this audit follows the file.
- **MSAA (now Ep105), beat 4 close** promising FXAA next: 
  falsified by the Dec 23, 2026 Alpha-to-Coverage insert
  (Alpha-to-Coverage, now Ep106, still sits between MSAA and
  FXAA, now Ep107). Unchanged by this pass; already in the
  ruling pile.
- **Display Calibration (now Ep67), beat 1:** "The profile
  gets its own episode later in the series." ICC Profiles
  moves 33→34 and Display Calibration 66→67; their relative
  order is unchanged, so this insert neither falsifies nor
  repairs the line — it still rides on the pending ICC-home
  decision (option B-after would make it true).
- **Production headers** (`script.md` line 1–3 blocks,
  `source.md` titles, code docstrings): numbers froze at
  various older maps across the fleet (e.g. Additive
  Blending's header reads "Episode 26 of the series (Alpha
  Compositing section, Episodes 22–27)" — now 27, section
  22–28). Metadata only, never spoken; earlier passes logged
  this class without rewriting it, and this pass does the
  same. The +1 shift adds one more layer to every header
  citing a number ≥ 26.

## 5. Checked and NOT falsified

- Alpha (Ep22) cites Episode Twenty-Four (Porter-Duff) and
  Episode Twenty-Five (Premultiplied Alpha) — both < 26,
  unchanged. ✓
- All spoken citations of Episodes 7, 8, 10 and 13 (LUT,
  Bilinear, Point Sampling, Premultiplied, Linear vs Gamma)
  — unchanged. ✓
- Color in Software internals: no numbered citations in
  narration; OCIO's close "Aces is next" and Resolve's
  "the previous episode" (ACES) ride on adjacencies the block
  shift preserves. ✓
- OpenEXR's closing handoff to RGBM, BC6H's "this pair of
  episodes", Display Fundamentals' two positional lines
  (projectors/screens), F-Number's "Last episode promised
  this visit", Absorption's Paint forward reference,
  Contrast's "neighbour": relative order and adjacencies all
  preserved by the block shift. ✓
- Distance counts entirely downstream of the insert
  (Polarization's "five episodes back" to the displays
  material; Display Calibration's "Twelve episodes of
  displays"): both endpoints shift together, distances
  unchanged. ✓
- Porter-Duff's "the last two episodes kept circling"
  (Alpha + Painter's Algorithm): entirely upstream of the
  insert. ✓

## Summary

- **Spoken lines falsified by this insert: 26 numbered
  mentions in 16 episodes (§1, mechanical +1 corrections
  listed) + 1 episode-count line (Linear vs Gamma, §2) + 1
  handoff that needs an owner ruling (Premultiplied Alpha's
  "That is the next episode.", §2).**
- **Owner rulings needed: the Premultiplied close (§2).**
  The §1 substitutions and the "Seven episodes ago" fix are
  mechanical but, per standing rules, still wait for the
  owner's go before any re-record.
- Written: 2 staged package descriptions + the 2 live staged
  uploads' descriptions (§3) — publishing-side corrections,
  bundled with the card-fix replacement pass.
- Pre-existing items (§4) are unchanged in kind; two of them
  (Trilinear's Bilinear citation, the MSAA/FXAA close) had
  their correct values shifted by this pass and are noted
  with their new values.
- No narration, description or metadata was changed by this
  audit.
