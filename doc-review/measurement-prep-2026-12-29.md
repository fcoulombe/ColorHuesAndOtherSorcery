# Measurement Section Preparation — Ep84–88 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 standing instruction ("keep
going and building episodes"), following the Screens, Projectors and
Paint preparation programs of the same day. Preparation only: no
narration changed, nothing re-recorded, nothing rebuilt, nothing
uploaded. Companion register: `measurement-fact-check-2026-12-29.md`
(157 claims — 151 correct · 5 imprecise · 1 wrong; the one wrong is
Ep85's past-tense codec promise, itemized there for a ruling). Mac
use this pass was read-only (census probing) — other build programs
were running on the Mac concurrently.

## 1. State census — none built; inputs complete; timings estimated, cards stale

- **All five episodes have never been built.** `out/` does not exist
  on the Mac or on the VM for measurement, psnr, delta-e, metamerism
  or gamut-coverage, and no `*with-intro-outro*` final exists
  anywhere. Like Screens Ep67–73 and Projectors Ep75–77, production
  stopped after inputs (Dec 21, 2026 template pass). Every input is
  present and verified on the VM (Mac folders match): 4 rendered
  beat clips each (1280×720) + 1 cinematic plate each (plate-lab,
  plate-screen, plate-swatches ×2, plate-display), 4/4 recorded
  Rueful Umbrella takes, 9 subtitle files (8 tracks + studio EN),
  7 translated scripts, panels/build scripts, chapters.md. Portrait
  clip folders are empty — portrait derives from panels at build,
  by design, as in the earlier sections. Finishing each is
  mechanical once the rulings below land: `clean_all.py <slug>`
  then `build_all.py <slug>` on the Mac.
- **Timings caveat — worse than Projectors.** All five
  `timings.json` files are the ESTIMATED word-share fallback
  (their `source` field says so, Dec 21, 2026): the ASR
  make_timings.py (faster-whisper small) was OOM-killed repeatedly
  on the memory-saturated VM and never re-run, so NO ASR pass —
  not even the base-model fallback the Projectors episodes carry —
  stands behind these episodes' sentence onsets. Sentence counts
  match the scripts, and every consumer falls back gracefully, but
  if the owner wants ASR-anchored timings they should be re-run
  (on the Mac) before the builds. His call — §5.
- **The five intro cards are stale twice over.** Verified from the
  settled card frame (6.5 s) of each folder's `intro-card.mp4`:
  every card prints an episode number — "Episode 79" (Measurement)
  through "Episode 83" (Gamut Coverage), the Dec 21, 2026
  numbering — violating the Dec 26 title-only card rule, and none
  carries its v2 hue. Measured accents ≈311° / 92° / 226° / 8° /
  143° against v2 targets (Measurement anchor 83.8°, golden-angle
  walk; nominal 83.8° / 221.3° / 358.8° / 136.3° / 273.8°, expected
  measured ≈111° / 248° / 26° / 163° / 301°). None of the five was
  among the 79 episodes re-keyed in the Dec 28 v2 pass. Card
  regeneration was deliberately NOT done in this pass: if the
  owner rules trim/split, positions and hues are recomputed then.

## 2. Length gate (Context.md) — all five OVER

Estimated finals = beat-clip sums + ≈17.0 s of cards (intro 10 s +
outro 6 s + join; the delta measured exactly on built Screens/Paint
siblings). Each estimate cross-checks against the fitted chapter
starts in the episode's own chapters.md (final beat start + its
beat length lands within ~2 s of the estimate).

| Episode | Beats sum | Est. final | Over by | Words |
|---|---|---|---|---|
| Ep84 What is Measurement? | 331.7 s | ~5:49 (348.7 s) | ~49 s | 758 |
| Ep85 What is PSNR? | 348.0 s | ~6:05 (365.0 s) | ~65 s | 816 |
| Ep86 What is Delta E? | 345.0 s | ~6:02 (362.0 s) | ~62 s | 783 |
| Ep87 What is Metamerism? | 327.1 s | ~5:44 (344.1 s) | ~44 s | 768 |
| Ep88 What is Gamut Coverage? | 353.3 s | ~6:10 (370.3 s) | ~70 s | 817 |

All five are ~790-word template episodes (758–817 narration words,
every one over the ~660-word hard cap). Nothing may be built or
staged over 5:00 without the owner's per-episode override.

### Trim sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00 means
cutting to the word targets below. Per-beat sketches are in the
fact-check register. Trims preferred throughout: a split renumbers
everything after it in the 172 order, and each episode is a single
argument.

- **Ep84 Measurement — cut 106 w → 652.** The three-instruments
  survey (beat 2) and the observer beat (beat 3) carry the
  redundancy; the fine-print close stays.
- **Ep85 PSNR — cut 145 w → 671** (second-deepest). Beat 4's "what
  PSNR is still for" restates beat 2's case and compresses hardest;
  the WRONG codec-promise line (fact-check register) is fixed in
  beat 1's re-record in the same pass.
- **Ep86 Delta E — cut 134 w → 649.** The 1994/2000 beat (beat 3,
  the longest at 219 w) compresses its worked examples to one;
  the IMPRECISE blue-primary line in beat 4 is corrected in the
  same pass.
- **Ep87 Metamerism — cut 98 w → 670** (lightest cut; the section's
  factually cleanest episode). Beats 3+4 tighten their second
  passes.
- **Ep88 Gamut Coverage — cut 155 w → 662** (deepest cut). Beat 4
  restates beats 1+3 and compresses to the reading-the-claim
  checklist; the IMPRECISE "quarter of the colors" line (it is
  30.6% on the episode's own figure) is corrected in beat 2's
  re-record in the same pass.

Any trim means whole-beat re-records (standing rule) — the owner's
call per episode: trim, split, or override.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: 95 frames extracted from the beat clips at 0.4 s / 3.2 s /
mid / end−1.5 s of every beat (16 per episode) plus 3 per plate;
every suspected failure re-viewed at full 1280×720. Portrait form
cannot be audited until a build exists. Full findings with frame
evidence: `files/hidden_files/measurement-visual-audit-2026-12-29.md`
(frames in the sibling `measurement-visual-audit-frames/` folder).

**Plates pass throughout** — the spectrophotometer/color-checker,
screen, swatch and display plates carry their subjects (Ep85's,
Ep87's and Ep88's plates borderline: on-subject but small/dim).
All constructions but one are flat 2D on clean dark panels;
capitalization is proper, no planning language on screen, no
"colour" in any show text. **Every failure is a text collision of
the Dec 27 known class in its pre-fix form** (these episodes were
built Dec 21, 2026, before the HDR_CLEAR gating fix): chip/card
boxes sized independently of their text so labels spill
symmetrically, centre-anchored lines wider than the frame, and
ungated sequential elements sharing one anchor. Fixable by the
same mechanism at build time if the owner orders it; audit only
here. Section-wide near-miss: spectral/reflectance curves drawn
at ~2–3 px — thin at TV distance under the coarseness standard.

- **Ep84 Measurement — FAIL (3)**, all in beat 2's closing state:
  both instrument-card footers wider than their cards, and the red
  "…Spiky spectrum — the approximation can fail" line clipped at
  the left frame edge and struck through by its own spectrum
  waveform. Beats 1/3/4 are the section's cleanest work.
- **Ep85 PSNR — FAIL (4 + 1 flag)**: beat 1 — MSE-grid label drawn
  over the grid cells; "Peak signal — 255" chip sub-line wider
  than its chip. Beat 2 — "Cheap" and "Unambiguous" card body
  lines overflow their cards. Flag: British "optimise" on screen
  (also in the narration script — a wording call, not a rendering
  bug).
- **Ep86 Delta E — FAIL (5)**: beat 1 end — headline and sub-line
  both clipped at the right edge. Beat 2 — the Lab construction is
  a perspective 3D axes drawing with hairline strokes (the
  section's ONLY pseudo-3D construction, against the Dec 28
  standard) and its L* axis strikes through the headline "CIE76 —
  pure geometry". Beat 3 — "Near-neutral re-stretch" / "Blue
  rotation term" chip labels collide between their boxes.
- **Ep87 Metamerism — FAIL (3)**: beat 3 mid — red line clipped at
  the left edge ("he hidden differences…"). Beat 3 end — the worst
  single frame in Ep84–87: the metamerism-index card lands on the
  live red line, hiding its middle, while the card's own sub-line
  is garbled by that text and runs past the card to the frame
  edge. Beat 4 — both observer chip labels wider than their chips.
- **Ep88 Gamut Coverage — FAIL (6, worst in section)**: beat 1 —
  headline/sub-line clipped right; chip stack strikes through the
  caption line, chip text cut at the edge. Beat 2 end — the entire
  right text column is clipped: 5 lines, including all three
  headline coverage percentages (the episode's key figures).
  Beat 3 — both "DCI-P3 over Pointer" labels wider than their
  chips; legend clipped right. Beat 4 — all three recap chip
  labels overflow and mutually garble.

## 4. Staging packages

**None can be assembled** — no masters exist for any of the five
episodes. They unblock in order: (1) owner's length-gate rulings
(§2), (2) card regeneration (title-only, v2 hues, §1),
(3) first build, (4) package. Nothing was uploaded. Staging
dispatch goes through the parent agent on the owner's word or the
standing staging rule.

## 5. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep84–88: trim / split / override, per §2.
2. Fact-check rulings: 1 wrong + 5 imprecise (register) — the wrong
   (Ep85's past-tense codec promise) and the Ep86/Ep88 imprecise
   fixes fold into the same re-record passes as those episodes'
   trims at ~zero extra length; decide them together with ruling 1.
3. Timings call: all five timings.json files are ESTIMATED
   word-share, never ASR'd; re-running make_timings.py on the Mac
   before the builds is his call (§1).
4. Visual-fix call: the §3 collision lists are the Dec 27 mechanism
   class — a gating fix at build time; Ep86 beat 2's Lab
   construction additionally needs a flat-2D redraw under the
   Dec 28 standard whenever that episode is built.
5. Card regeneration for Ep84–88 (title-only, v2) — sequenced
   after ruling 1, since trims/splits can move positions and hues.
