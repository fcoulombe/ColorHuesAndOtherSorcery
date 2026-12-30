# Screens Section Preparation — Ep65–73 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 instruction ("Start working on the
next section until I review the recent work"). Preparation only: no
narration changed, nothing re-recorded, nothing rebuilt, nothing uploaded.
Companion register: `screens-fact-check-2026-12-29.md` (255 claims —
241 correct · 6 imprecise · 8 wrong; all 8 wrong are renumber/displacement
casualties, itemized there for rulings).

## 1. State census — the section is NOT in the state the records imply

- **Ep65 Display Fundamentals and Ep66 Screens Technology are complete**:
  landscape + portrait masters on the Mac (canonical) and the VM, v2 cards
  verified (in the Dec 28 v2 table), 7 subtitle tracks each **by design**
  (single Portuguese track, no pt-BR/pt-PT split). Durations: Ep65
  209.200 s, Ep66 244.667 s — both inside the 5:00 gate.
- **Ep67–73 (CRT, LCD and Mini LED, QLED, OLED, Plasma, MicroLED, Display
  Calibration) have never been built.** No joined finals exist on the Mac
  or the VM, in either orientation. This was deliberate: each folder's
  manifest.md (Dec 21, 2026) documents an owner pipeline change that
  stopped production after inputs, before build_umbrella/join. Every input
  is present and verified: 4 beat clips each (1280×720), cinematic plate,
  recorded Rueful Umbrella narration (4/4 takes), timings, 8 subtitle
  tracks + studio EN, translated scripts, panels and headers. Portrait
  clips folders are empty by design (portrait segments derive from panels
  at build time). Finishing each is mechanical once the rulings below
  land: `clean_all.py <slug>` then `build_all.py <slug>` on the Mac.
- **The seven episodes' intro cards are stale twice over** (verified from
  rendered card frames): every card prints an episode number — "Episode
  62" (CRT) through "Episode 68" (Display Calibration), the Dec 24/25
  numbering — violating the Dec 26 title-only card rule, and none carries
  its v2 hue (measured accents ≈ 130°/270°/40°/190°/320°/100°/240° vs v2
  targets ≈ 272°/50°/187°/325°/102°/240°/17.5°). The seven were not among
  the 79 episodes re-keyed in the v2 pass. Cards must be regenerated
  (title-only, v2) before any build — deliberately NOT done in this pass:
  if the owner rules trim/split on the over-gate episodes, positions and
  hues change again.
- Task-framing correction: "Screens portraits awaiting verdicts" cannot
  refer to Ep67–73 finals — none exist. Any earlier impressions of those
  episodes came from clips/panels, not finished cuts.

## 2. Length gate (Context.md) — all seven unbuilt episodes are OVER

Estimated finals = beat-clip sums + 17.02 s of cards (the delta measured
exactly on Ep65: plain 192.171 → full 209.200; Ep66 confirms it).

| Episode | Est. final | Over by |
|---|---|---|
| Ep67 CRT | ~5:59 (358.7 s) | ~59 s |
| Ep68 LCD and Mini LED | ~5:52 (351.8 s) | ~52 s |
| Ep69 QLED | ~5:53 (352.9 s) | ~53 s |
| Ep70 OLED | ~5:59 (358.7 s) | ~59 s |
| Ep71 Plasma | ~6:05 (365.3 s) | ~65 s |
| Ep72 MicroLED | ~5:54 (354.0 s) | ~54 s |
| Ep73 Display Calibration | ~5:59 (359.2 s) | ~59 s |

These are the Dec 20–21 ~790-word template episodes. Nothing may be built
or staged over 5:00 without the owner's per-episode override.

### Trim/split sketches (proposals only — no action taken)

At the fleet's narration rate, landing ≤5:00 means cutting ~160–190 words
(~20–24%) per episode, or splitting. Trims preferred throughout: a split
renumbers everything after it in the 172 order.

- **Ep67 CRT — trim ~170 w**: compress beat 2's interlace/progressive
  passage and beat 4's history tail. (Split rejected: beat 4 alone is
  ~90 s, too short to stand alone.)
- **Ep68 LCD and Mini LED — trim ~160 w**: beat 1's layer walk loses its
  second detail pass; beat 4's cost paragraph compresses. (A LCD / Mini
  LED split is structurally clean but renumbers the back half of the
  series.)
- **Ep69 QLED — trim ~160 w**: beat 3's naming history (SUHD, the QLED
  Alliance) compresses by half; beat 4's QDEL outlook to essentials.
- **Ep70 OLED — trim ~170 w**: beat 2's WRGB dilution passage and beat
  4's defense list compress. (Beat 3 QD-OLED is a natural episode seed;
  split cost as above.)
- **Ep71 Plasma — trim ~190 w** (deepest cut; longest episode): beat 4's
  five-cause list compresses to three; beat 3's Kuro passage trims.
- **Ep72 MicroLED — trim ~165 w**: beat 3 keeps both transfer routes, cuts
  the elaboration; beat 4's Micro OLED aside compresses.
- **Ep73 Display Calibration — trim ~170 w**: beat 2's target list
  compresses (the list is also on screen); beat 4's verify passage
  trims. Decide together with the owner's rulings on the ICC-orphaned
  beat-1 line and the beat-4 close (fact-check register, WRONG 7–8) so
  any re-record lands in one pass.

Any trim means whole-beat re-records (standing rule) — the owner's call
per episode: trim, split, or override.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: Ep65/66 sampled from their landscape AND portrait finals at every
true segment start (+0.4 s / +1.4 s, the gate zone) plus beat interiors;
Ep67–73 sampled inside each beat clip (0.4 s, 3.2 s, mid, end −1.5 s) —
their portrait form cannot be audited until a build exists. Plates pass
throughout: in this section the phenomenon is on a screen, and the plates
carry it (CRT static and sunset pixel structure, MicroLED video wall,
grading suite, moon/blooming demos). All constructions are flat 2D — no
pseudo-3D tilt anywhere. **The failures are text collisions, and they are
the Dec 27 known class**: sequential annotation elements sharing one
anchor (the headline line or the bottom band) without gating, in episodes
built Dec 20–21, 2026 — before the Dec 27 mechanism fix (HDR_CLEAR
gating) that the fixed sections received. Fixable by the same mechanism
if the owner orders a fix pass; audit only here.

- **Ep65 Display Fundamentals — PASS** (landscape + portrait). Flat
  diagrams, plates carry the phenomena, no collisions in samples.
- **Ep66 Screens Technology — FAIL, landscape only** (portrait layout
  separates the elements and passes): the family-name header pill sits
  ON the diagram headline for the first ~1.5–3 s of the LCD, Mini LED
  and QLED segments ("PICTURE STATE — crystals twis[t, light passes]"
  confirmed at +0.4 s and +1.4 s). Observation: the LCD diagram's
  on-screen "~16% leaks" figure has no narration counterpart.
- **Ep67 CRT — FAIL (1)**: beat 1, mid-beat — the "One spot at a time"
  chip and the line "Nothing inside the tube holds a frame — there is
  no frame to hold" overlap at the bottom of the tube diagram.
  Borderline: the tube envelope in beats 1/4 is drawn at hairline weight
  (beam/mask elements are bold; the Optics coarseness standard would
  thicken the outline).
- **Ep68 LCD and Mini LED — FAIL (2)**: beat 3 start — the "4K: about
  8.3 million pixels" and "A zone is not a pixel" chips overlap the
  headline "Thousands of small lights — and the arithmetic"; beat 4
  end — the closing line "Judged honestly, Mini LED is still the best
  an LCD has ever been" strikes through the two dimming-algorithm chips.
- **Ep69 QLED — FAIL (4)**: beat 1 — the large red quantum-dot graphic
  covers part of the headline, and the "Smaller still — blue" label is
  struck through by its own wavelength curve; beat 2 mid — the "Wide
  gamut" / "Color volume" chips overlap the headline; beat 3 — the two
  2017 timeline labels collide ("Samsung" / "The QLED Alliance"
  captions garbled on top of each other in every sampled frame); beat 4
  end — the "Not a television you can buy" chip overlaps the headline.
- **Ep70 OLED — FAIL (3)**: beat 1 — "Off is truly off" chip overlaps
  the headline tail; beat 3 end — "Nothing is filtered away" chip
  overlaps the headline; beat 4 end — the "Next —" line and "A held
  shape ages its pixels faster — the ghost stays" overlap at the bottom.
- **Ep71 Plasma — FAIL (2 + near-miss)**: beat 1 mid — "Gas breaks down
  into plasma" chip overlaps the headline; beat 3 end — "The emissive
  ideal made ordinary — a screen of little lamps" overlaps "Cells that
  stay off make almost no light — and the picture holds from wide
  angles". Near-miss: beat 4's closing pair stacked tight, and the
  "Not on the list: burn-in" chip's sub-line runs to the right frame
  edge.
- **Ep72 MicroLED — FAIL (5, worst in section)**: beat 1 end — the
  caption strikes through the "Inorganic — far brighter, long life"
  chip; beat 2 — "The Wall, 2018" chip overlaps the headline tail;
  beat 3 start — the "3840 × 2160 × 3" chip overlaps the headline AND
  the bottom line "The television needs the dies small. The transfer
  wants them big" is clipped at the left frame edge; beat 4 end —
  "Not MicroLED: Micro OLED" chip overlaps the headline.
- **Ep73 Display Calibration — FAIL (1)**: beat 3 — the Colorimeter and
  Spectrophotometer cards' footer lines run full-width and collide
  between the cards ("…never the spectr—" / "—Slower, pricier…"
  merged), in both sampled frames.

Frame evidence: contact sheets and per-frame PNGs retained from this
pass (beat-start gate frames for Ep65/66 in both orientations; four
samples per beat for Ep67–73).

## 4. Staging packages

- `publishing/staging/screens-section/ep65-display-fundamentals/` and
  `ep66-screens/` assembled from the verified Mac masters: landscape
  master, 7 plain + 7 derived studio subtitle files (single Portuguese
  track, by design), `thumbnail.png` (landscape card frame at 6.5 s),
  `description.txt` reconciled to the 172 order — Ep65's Previous is
  Ep64 White Balance (`_jkt-pvax4g`); links for not-yet-uploaded
  neighbours point at the master playlist and are reconciled by the
  publishing chat at staging, per prior sections' practice.
- **Ep67–73 packages cannot be assembled** — no masters exist. They
  unblock in order: (1) owner's length-gate rulings (§2), (2) card
  regeneration (title-only, v2 hues, §1), (3) first build, (4) package.
- Nothing was uploaded. Staging dispatch goes through the parent agent
  on the owner's word or the standing staging rule.

## 5. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep67–73: trim / split / override, per §2.
2. Fact-check rulings: 6 imprecise + 8 wrong (register), incl. the
   ICC-orphaned line in Ep73 beat 1 (status re-verified in place:
   present verbatim; no profile episode exists in the 172 order).
3. Visual-fix call: the §3 collision list is the Dec 27 mechanism class;
   a gating fix pass is available when he wants it (Ep66 landscape;
   Ep67–73 at build time, before first staging).
4. Card regeneration for Ep67–73 (title-only, v2) — sequenced after
   ruling 1, since trims/splits can move positions and hues.

*Package note (Dec 29, 2026): the first transfer of the Ep65 master was
caught mid-copy and failed verification (moov atom missing); both masters
were re-copied singly and md5-verified against the Mac — Ep65
`e42fc3b32ce36fac417f39ad592d48c6`, Ep66 `e35f94ca8ba79534864ff664eebf59cf`.
Verify byte counts/md5 before trusting any staging copy.*
