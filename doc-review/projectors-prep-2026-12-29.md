# Projectors Section Preparation — Ep74–77 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 instruction ("Go and start
working on next section"), following the Screens preparation program
of the same morning. Preparation only: no narration changed, nothing
re-recorded, nothing rebuilt, nothing uploaded. Companion register:
`projectors-fact-check-2026-12-29.md` (140 claims — 138 correct ·
1 imprecise · 1 wrong; the one wrong is the standing LCoS closing
handoff, itemized there for a ruling).

## 1. State census — one built, three prep-ready (never built)

- **Ep74 Projectors Technology is complete**: landscape + portrait
  masters on the Mac (canonical), verified in place Dec 29, 2026 —
  205.333 s in both orientations, **7 subtitle streams in each final
  (single Portuguese track) — the 7-track state is BY DESIGN**,
  confirmed in the file, not just in the records. Plain cut 188.301 s.
  Cards are v2 and title-only: the Dec 28, 2026 v2 verification
  table records target measured hue 163.2° against card measurements
  163.1°/163.2°/163.7°, and the settled card frame was re-verified
  from the staged master this pass (title only, no number). The VM
  `out/` copies are the older Dec 26 joins (pre-v2 cards) — the Mac
  finals govern.
- **Ep75 DLP, Ep76 3LCD and Ep77 LCoS have never been built.** `out/`
  is empty on the Mac and on the VM. Like Screens Ep67–73, this was
  deliberate: each folder's manifest.md (Dec 21, 2026) documents the
  owner's prep-only pipeline change — every input in place, the
  final build left for the owner's Mac. Inputs verified complete on
  BOTH machines this pass: 4 beat clips each (1280×720), 4/4 recorded
  Rueful Umbrella takes, timings.json, 9 subtitle files (8 tracks +
  studio EN), 7 translated scripts, panels/build scripts, chapters.
  Finishing each is mechanical once the rulings below land:
  `clean_all.py <slug>` then `build_all.py <slug>` on the Mac.
  - One input caveat carried from the manifests: the three
    timings.json files were produced with the faster-whisper **base**
    model (the small model was repeatedly OOM-killed on the shared
    VM on Dec 21, 2026). Sentence counts match the scripts exactly
    (DLP 9/9/10/10, 3LCD 12/10/8/16, LCoS 10/9/10/14), and every
    consumer falls back gracefully — but if the owner wants
    small-model timings, they should be re-run on the Mac before
    the builds.
- **The three episodes' intro cards are stale twice over — on both
  machines.** The Mac copies (the Dec 21, 2026 regeneration the
  manifests describe) print episode numbers — "Episode 68" (DLP),
  "Episode 69" (3LCD), "Episode 70" (LCoS), the Dec 21 numbering —
  violating the Dec 26 title-only card rule, and their measured
  accents (≈240° / ≈21° / ≈156°) match no v2 target (nominal
  274.2° / 51.7° / 189.2°; expected measured ≈300.7° / ≈78.2° /
  ≈215.7° under the section anchor 136.7° golden-angle table). The
  VM copies are older still (they print "Episode 70 / 71 / 72",
  accents ≈156° / ≈295° / ≈71°). None of the three was among the
  episodes re-keyed in the Dec 28 v2 pass. Cards must be regenerated
  (title-only, v2) before any build — deliberately NOT done in this
  pass: if the owner rules trim/split, positions and hues change
  again.

## 2. Length gate (Context.md) — all three unbuilt episodes are OVER

Estimated finals = beat-clip sums + 17.03 s of cards (the delta
measured exactly on Ep74: plain 188.301 → full 205.333). Each
estimate cross-checks against the fitted total in the episode's own
chapters.md (within ~2 s; the chapters figures run slightly higher).

| Episode | Est. final | Over by |
|---|---|---|
| Ep75 What is DLP? | ~5:34 (333.7 s; chapters ≈5:36) | ~34 s |
| Ep76 What is 3LCD? | ~5:57 (356.9 s; chapters ≈6:00) | ~57 s |
| Ep77 What is LCoS? | ~6:09 (368.7 s; chapters ≈6:11) | ~69 s |

These are the Dec 20–21 ~790-word template episodes (780 / 804 / 801
narration words). Ep74 (205.333 s) is inside the gate. Nothing may be
built or staged over 5:00 without the owner's per-episode override.

### Trim/split sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00 means
cutting the words below, or splitting. Trims preferred throughout: a
split renumbers everything after it in the 172 order.

- **Ep75 DLP — trim ~85 w**: beat 2's Hornbeck history passage
  (1977 → 1987, ~110 w) compresses to its essentials; beat 4's
  light-source family tour (LED / laser-phosphor / RGB laser)
  tightens. The mechanism beats (1 and 3) are the episode's core and
  stay whole.
- **Ep76 3LCD — trim ~135 w**: beat 2's source-family passage (lamp
  / LED / laser-phosphor — ground the survey and Ep75 also cover)
  compresses; beat 4's setup restates the survey's white-segment
  example before answering it — the restatement trims, the
  measurement itself stays; beat 1's path walk loses its second
  detail pass.
- **Ep77 LCoS — trim ~160 w** (deepest cut; longest episode): beat
  3's roll of the departed (Canon, Philips, the smaller makers)
  compresses to the two or three names that carry the point; beat
  4's bill partly restates beats 1–2 and tightens. **Decide
  together with the owner's ruling on the beat-4 closing handoff
  (fact-check register, WRONG 1)** so any re-record lands in one
  pass.

Any trim means whole-beat re-records (standing rule) — the owner's
call per episode: trim, split, or override.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: Ep74 sampled from its landscape AND portrait finals at every
beat start (+0.4 s / +1.4 s, the gate zone) plus beat interiors;
Ep75–77 sampled inside each beat clip (0.4 s, 3.2 s, mid, end −1.5 s)
— their portrait form cannot be audited until a build exists. Plates
pass where they appear: Ep74's beam plate (beat 1) and prism plate
(beat 3) carry their phenomena outright. All constructions in the
section are flat 2D — no pseudo-3D tilt anywhere. **The failures are
text collisions, and they are the Dec 27 known class**: sequential
annotation elements sharing one anchor (the headline line, a chip
row, or the caption band) without gating, in episodes built or
prepped Dec 20–21, 2026 — before the Dec 27 mechanism fix (HDR_CLEAR
gating) that the fixed sections received. Fixable by the same
mechanism if the owner orders a fix pass; audit only here.

- **Ep74 Projectors Technology — FAIL (3 + 1 borderline)**:
  landscape — beat 5's "RGB Laser" topic-header pill sits ON the
  diagram headline "UHP lamp — ageing over its life", hiding its
  tail ("…ageing ov—") for the pill's duration. Portrait — beat 2's
  "DLP" header pill covers the middle of the headline "DMD —
  millions of tiny mirrors"; beat 2's burned caption band crosses
  the color wheel and the "Rainbow effect" strip, which itself runs
  off the right frame edge; beat 6's closing line "White brightness
  ≠ colour brightness" is struck through by the caption band
  ("Some designs add a shortcut"). Borderline: portrait beat 4's
  "LCoS — light bounces off" label sits on the beam line it names.
- **Ep75 What is DLP? — FAIL (3)**: beat 1 end — the line "One
  mirror, two positions — no in-between" runs into the "DMD" chip,
  the two texts overlapping ("in-betwee—DMD"); beat 2 — the label
  "Binary bit planes — each one weighted" is struck through by the
  beam bar it annotates; beat 3 end — the "The white segment" and
  "Rainbow artifact" chips sit on the headline "One chip, a wheel,
  and color in sequence", hiding its middle. Borderline: beat 4's
  three-chip light-path lines are drawn at hairline weight (the
  Optics coarseness standard would thicken them).
- **Ep76 What is 3LCD? — FAIL (3)**: beat 2 end — the Lamp / LED /
  Laser phosphor chips sit ON the headline "All three colors, all
  the time", hiding its middle; beat 2 — the "No rainbow artifact"
  chip runs off the right frame edge, its sub-line ("The colors
  were never separated in time") clipped mid-sentence; beat 2 —
  the "Organic layers — degrade with heat" / "Inorganic — holds
  the picture" labels are struck through by the layer bars they
  annotate. Borderline: beat 1's light-path diagram is drawn at
  hairline weight throughout.
- **Ep77 What is LCoS? — FAIL (4 + 1 near-miss)**: beat 1 end — the
  fill-factor labels collide at the chip stack ("LCoS — about 90%
  live picture" and "Transmissive — roughly 50 to 70%" garble
  together against the "Glass seal" label); beat 2 end — the line
  "The best native contrast of the three" runs into the "Wire grid
  polarizers" chip; beat 3 end — the timeline labels "SXRD — Sony"
  and "Intel" overlap ("Son—Intel") and their sub-lines garble
  together and run off the right frame edge (the same failure as
  Ep69 QLED's 2017 timeline in the Screens audit); beat 4 end —
  the closing line "Next — the light itself, and how we perceive
  it" sits ON the headline "The bill comes in four parts".
  Near-miss: beat 3's "Canon XEED" chip sub-line is wider than its
  chip and reaches the right frame edge.

Frame evidence: contact sheets and per-frame PNGs retained from this
pass (beat-start gate frames for Ep74 in both orientations; four
samples per beat for Ep75–77).

## 4. Staging packages

- `publishing/staging/projectors-section/ep74-projectors/` assembled
  from the verified Mac master: landscape master (md5
  `fa2bb5738644ab438f4c89d6637668ac`, byte-identical to the Mac
  final), 7 plain + 7 derived studio subtitle files (single
  Portuguese track, by design; studio files are the plain files
  shifted +10.000 s to the with-intro-outro timeline, the
  established package derivation), `thumbnail.png` (landscape card
  frame at 6.5 s — title-only, v2 hue), `description.txt` reconciled
  to the 172 order — chapters from the recorded beat starts; the
  Previous (Ep73 Display Calibration) and Next (Ep75 DLP) links
  point at the master playlist, since neither neighbour is
  uploaded, and are reconciled by the publishing chat at staging,
  per prior sections' practice.
- **Ep75–77 packages cannot be assembled** — no masters exist. They
  unblock in order: (1) owner's length-gate rulings (§2),
  (2) card regeneration (title-only, v2 hues, §1), (3) first build,
  (4) package.
- Nothing was uploaded. Staging dispatch goes through the parent
  agent on the owner's word or the standing staging rule.

## 5. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep75–77: trim / split / override, per §2.
2. Fact-check rulings: 1 wrong + 1 imprecise (register) — the wrong
   is Ep77's closing handoff (the standing LCoS Light pointer);
   decide it together with ruling 1 so any re-record lands in one
   pass.
3. Visual-fix call: the §3 collision lists are the Dec 27 mechanism
   class; a gating fix pass is available when he wants it (Ep74 —
   both orientations, it is otherwise staging-ready; Ep75–77 at
   build time, before first staging).
4. Card regeneration for Ep75–77 (title-only, v2) — sequenced after
   ruling 1, since trims/splits can move positions and hues.
5. Timings call: the three timings.json files are base-model ASR;
   re-running them with the small model on the Mac before the
   builds is his call (§1).
