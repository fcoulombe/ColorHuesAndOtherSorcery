# Video Codecs Section Preparation — Ep96–101 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 standing instruction
("keep going and building episodes"), following the Screens,
Projectors, Paint, Measurement and Image Codecs preparation
programs of the same day. Preparation only: no narration
changed, nothing re-recorded, nothing rebuilt, nothing
uploaded. Companion register: `video-codecs-fact-check-2026-12-29.md`
(125 claims — 124 correct · 1 imprecise · 0 wrong). Mac use
this pass was read-only (census probing, plus copying the one
canonical master out for its staging package).

**Ep101 CICP is flagged throughout as EXCLUDED:** the owner
deprioritized it outright on Dec 26, 2026 ("We don't care for
a while about cipc so we want to spend our cycles on more
recent stuff"). It is censused like the others and its package
is assembled for the record, but it belongs to no build or
staging program until he says otherwise.

## 1. State census — five prep-ready (never built), one built

- **Ep96–100 have never been built.** No `out/` finals exist
  on the Mac or the VM for video-codec-fundamentals, h264,
  h265, vp9-and-family or av1. Like Screens Ep67–73,
  Projectors Ep75–77, Measurement Ep84–88 and Image Codecs
  Ep89–92, production stopped after inputs under the
  Dec 21, 2026 prep-only ruling: every input is complete and
  verified — 4 rendered beat clips each (1280×720), 4/4
  recorded Rueful Umbrella takes, 9 subtitle files (8 tracks
  + studio EN), 7 translated scripts, panels/build scripts,
  chapters. **Unlike Image Codecs Ep89–92, the rendered beat
  clips exist on BOTH machines** — Mac and VM clip durations
  agree to the frame on all twenty clips, so the VM is a
  complete mirror for this section. Finishing each is
  mechanical once the rulings below land: `clean_all.py
  <slug>` then `build_all.py <slug>` on the Mac.
- **Ep101 CICP is built — and the two machines hold
  DIFFERENT finals (census contradiction, resolved).** The
  Mac master is 248.700 s in both orientations, 8 subtitle
  streams, md5 `698e4c2e…` (landscape), and its embedded
  intro card is the v2 card (title-only, accent measured
  ≈30° against the ≈25.5° expected for Video Codecs
  position 6). The VM `out/` copy is 247.333 s, md5
  `dfc49e6f…`, and embeds the PRE-v2 card (title-only but
  magenta, accent ≈277°). The folder's loose
  `intro-card.mp4` files also differ between machines
  (both v2-orange, different encodes). By the standing
  rule the Mac finals govern: the 248.700 s Mac master is
  canonical, the VM copy is a stale pre-v2 join — the same
  shape as the Ep93–95 md5 divergence in the Image Codecs
  census. The staging package in §4 carries the Mac file,
  md5-verified after transfer. (The standing record's
  "247.33 s, 8 tracks" figure is the VM copy; the
  canonical-duration list's "248.70 (Mac)" is the master.)
  CICP's old staged upload no longer exists on the channel;
  none of this re-opens the episode — it stays deprioritized.
- **Timings provenance:** Ep96–100 `timings.json` files are
  the faster-whisper **base** model fallback (their `source`
  fields say so; the small model was OOM-killed under the
  Dec 21, 2026 VM production load — the same state as the
  Projectors and Image Codecs unbuilt episodes, better than
  Measurement's estimated timings). Ep101's timings are the
  small model proper. Sentence counts match the scripts.
- **Cards:** Ep96–100 cards are stale twice over, verified
  from the settled frame (6.5 s) of each folder's
  `intro-card.mp4`: every card prints an episode number
  from the Dec 21, 2026 map — "Episode 87" (Fundamentals),
  "88" (H.264), "89" (H.265), "90" (VP9), "91" (AV1) —
  violating the Dec 26 title-only rule, and none carries
  its v2 hue (measured accents ≈331° / 120° / 255° / 27° /
  160° against v2 targets for anchor 31.0° golden-angle
  positions 1–5, nominal 31.0° / 168.5° / 306.0° / 83.5° /
  221.0°, expected measured ≈58° / 195.5° / 333° / 110.5° /
  248°). None of the five was among the 79 episodes
  re-keyed in the Dec 28 v2 pass. Ep101's card is the
  exception: title-only, v2 hue verified (≈30° vs ≈25.5°
  expected, position 6, nominal 358.5°). Regeneration of
  the five was deliberately NOT done here: if the owner
  rules trim/split, positions and hues are recomputed then.
  (Ep96–100 titles also lack the "What is…?" form in
  sections.json — the same records question as Ep89–92,
  §5, not changed here; sections.json marks all five
  "planned" though they are fully prepped.)

## 2. Length gate (Context.md) — all five unbuilt episodes OVER

Estimates = beat-clip sums + ≈17.0 s of cards (the delta
measured exactly on built siblings); each cross-checks
against the episode's own chapters.md fitted starts within
~2 s. Ep101 is a built final, measured, and under the gate.

| Episode | Beats sum | Final / est. | Over by | Words |
|---|---|---|---|---|
| Ep96 Video Codec Fundamentals | 335.5 s | ~5:52 (352.5 s) | ~52 s | 769 |
| Ep97 H.264 | 330.6 s | ~5:48 (347.6 s) | ~48 s | 778 |
| Ep98 H.265 | 347.5 s | ~6:04 (364.5 s) | ~64 s | 849 |
| Ep99 VP9 and Family | 309.1 s | ~5:26 (326.1 s) | ~26 s | 735 |
| Ep100 AV1 | 310.9 s | ~5:28 (327.9 s) | ~28 s | 755 |
| Ep101 What is H.273 / CICP? | built | **248.700 s ✓** | — | — |

All five unbuilt episodes are template episodes over the
~660-word hard cap (735–849 words; Ep98 is the wordiest
episode measured in any section prepped today — its beats 3
and 4 alone run 255 and 251 words). Nothing may be built or
staged over 5:00 without the owner's per-episode override.

### Trim sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00
means cutting to the word targets below. Trims preferred
throughout: a split renumbers everything after it in the
172 order.

- **Ep96 Fundamentals — cut ~120 w → ~649.** Beat 3's
  motion/residual walk and beat 4's GOP passage restate
  beat 1's framing and beat 2's frame kinds; the seek and
  error-propagation points land once each instead of twice.
- **Ep97 H.264 — gate cut ~112 w → ~666; cap-respecting
  cut ~118 w → ~660.** Beat 2's three-tool tour (motion,
  intra, inter) compresses its worked examples to one per
  tool; beat 4's adoption recap tightens to the Blu-ray /
  broadcast / universal-language points.
- **Ep98 H.265 — gate cut ~158 w → ~691; cap-respecting
  cut ~189 w → ~660 (deepest cut in the section).** Beats
  3+4 are the overgrowth: the landing tour (broadcast,
  UHD Blu-ray, iPhone, HEIF) compresses to its four facts
  without the second pass over each, and the licensing
  thicket keeps the three pools and the no-single-agreement
  point while shedding its restatements.
- **Ep99 VP9 — gate cut ~62 w → ~673; cap-respecting cut
  ~75 w → ~660 (lightest with Ep100).** Beat 1's On2
  history and beat 3's YouTube numbers each tighten by a
  sentence or two; the WebM grant terms stay verbatim.
- **Ep100 AV1 — gate cut ~68 w → ~687; cap-respecting cut
  ~95 w → ~660.** Beat 3's grain passage compresses its
  explanation to one pass; beat 4's adoption tour keeps
  Netflix, A17 Pro and RTX 40 and sheds its framing
  repeats. **Decide together with the fact-check ruling
  on beat 4's Netflix figure (register, IMPRECISE 1)** so
  any re-record lands in one pass.

Any trim means whole-beat re-records (standing rule) — the
owner's call per episode: trim, split, or override. Ep101
needs no ruling: it is under the gate and excluded anyway.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: 90 frames extracted from the beat clips at 0.4 s /
3.2 s / mid / end−1.5 s of every beat (16 per episode) plus
plate midpoints for Ep96–100; Ep101 sampled at 8 points
across its built final. Every suspected failure re-viewed
at full 1280×720. Portrait forms of Ep96–100 cannot exist
until a build. Full findings with frame evidence:
`files/hidden_files/video-codecs-visual-audit-2026-12-29.md`
(frames in the sibling `video-codecs-visual-audit-frames-2026-12-29/`
folder).

**Plates pass throughout** — dark editing-suite, stream,
moon, circuit-board and film-scanner plates, concept-true,
no people, no readable text (the suite and stream plates
recur across Ep96/97/99 and the neon suite plate across
Ep97/98 — reuse inside one section, noted, not a failure).
All constructions are flat 2D on clean dark panels — no
pseudo-3D anywhere in the section. **Every failure is a
text collision of the Dec 27 known class in its pre-fix
form** (these episodes were prepped Dec 21, 2026, before
the HDR_CLEAR gating fix): text drawn center-anchored at
natural width regardless of its chip or card, diagrams
drawn over caption baselines, ungated sequential elements
sharing one anchor. Fixable by the same mechanism at build
time; audit only here.

- **Ep96 Fundamentals — FAIL (2 sites, both in beat 3):**
  the "Motion estimation" / "Motion compensation" chips
  sit on the headline line, hiding its words, with both
  sub-lines spilling past their chip edges; at beat end
  the closing line strikes through the residual card,
  garbling its title.
- **Ep97 H.264 — FAIL (5, worst in section):** beat 2's
  three card captions run at full width across the row
  and overlap each other, the Motion diagram spills below
  its card, and the Intra diagram covers its own card
  title; beat 3's packer sub-lines are wider than their
  cards and the High chip's sub-line spills; beat 4's bar
  label runs off the right frame edge and the first
  chip's label spills both sides of its chip.
- **Ep98 H.265 — FAIL (3, all in beat 2):** the left
  card's title is wider than its card and clipped at the
  card edge; both cards' diagrams spill below their
  bottom borders with the caption lines struck through
  by the border line; the intra-modes strip's label
  extends past the strip's right edge.
- **Ep99 VP9 — FAIL (2):** beat 1's three-chip row is a
  pile-up — the first two chips' titles overlap
  ("On2VP8"), sub-lines garble together, the third runs
  off the right frame edge; beat 3's "Chrome and Firefox
  shipped it" chip title is wider than its chip.
- **Ep100 AV1 — FAIL (3):** beat 1's chip titles spill
  off their chips and the shared sub-line runs
  continuously across all three, struck through their
  bottom borders; beat 2's superblock diagram overlaps
  its own caption line; beat 3's grain-chip sub-lines
  spill into each other and past the last chip's edge.
- **Ep101 CICP — PASS in samples.** Constructions flat
  and contained; the one "colour" on screen ("The colour
  description box") is this episode's documented standing
  exception. Excluded from build programs regardless.

## 4. HEADERS sweep — the Measurement defect does NOT recur

Prompted by the Measurement build (Dec 29, 2026): all five
Measurement `build_umbrella.py` files carried a hardcoded
HEADERS list copied from the Reflection episode, burning
wrong beat titles into every opening — caught only by
frame audit. This pass swept `build_umbrella.py` HEADERS
against `panels.py` TITLES across every remaining
unbuilt/unprepped section, plus the produced Filtering
pair and the just-built Image Codecs episodes. **Nothing
was fixed — findings only.**

- **Video Codecs (6/6 match):** video-codec-fundamentals,
  h264, h265, vp9-and-family, av1, h273-cicp — HEADERS
  identical to panels TITLES in every file.
- **Filtering (7/7 match):** point-sampling,
  bilinear-filtering, mipmapping, trilinear-filtering,
  anisotropic-filtering, mitchell-filtering,
  lanczos-resampling — all match. The produced pair
  Ep107 Mitchell / Ep108 Lanczos is verified from
  sources here (their staged finals were frame-audited
  at staging in their own program).
- **Anti-Aliasing (5/6 match; 1 absent):** aliasing,
  supersampling, msaa, fxaa, taa all match.
  **alpha-to-coverage (Ep112) has no folder at all** —
  no `episodes/alpha-to-coverage/` exists on the VM, so
  there is no build_umbrella.py or panels.py to sweep;
  consistent with its standing state (structural setup
  only, production not commissioned), recorded here as
  the sweep's one absence.
- **Convolution (5/5 match):** convolution-kernel,
  gaussian-blur, sharpening, edge-detection,
  bilateral-filter.
- **Image Codecs (7/7 match), re-verified:** image-codec-
  fundamentals, tga-jpeg-png, hardware-image-codecs, bc7,
  rgbm, openexr, bc6h — all match, including the four
  built in the Dec 29 trim program.

Net: 30 of 31 in-scope episodes carry HEADERS identical
to their panels TITLES; the Reflection-copy defect is
confined to the already-fixed Measurement five. No
mismatch is outstanding anywhere in the swept scope.

## 5. Staging packages

Assembled under `files/publishing/staging/video-codecs-section/`
for the section's one built episode:

- `ep101-h273-cicp/` — the **Mac-canonical** landscape
  master (transferred this pass, md5-verified against the
  Mac: `698e4c2ef4385db8a44e93235c652cbd`), 248.700 s,
  8 subtitle streams, 16 subtitle files (8 plain + 8
  studio from the episode folder), `thumbnail.png` (card
  frame at 6.5 s from the master — title-only, v2), and
  `description.txt` reconciled to the 172 order (Ep100
  AV1 → Ep101 → Ep102 Point Sampling, both neighbours
  un-uploaded and on the master-playlist placeholder).
  **Package assembled for the record but NOT stageable**:
  Ep101 is excluded on the owner's deprioritization
  ruling (§ header) — it does not join any staging queue
  until he lifts that.
- **Ep96–100 packages cannot be assembled** — no masters
  exist. They unblock in order: (1) owner's length-gate
  rulings (§2), (2) card regeneration (title-only, v2
  hues, §1), (3) first build, (4) package.

Nothing was uploaded. Staging dispatch goes through the
parent agent on the owner's word or the standing staging
rule — with Ep101 carved out per above.

## 6. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep96–100: trim / split /
   override, per §2 (Ep100's pairs with the fact-check
   ruling, item 2). Ep101 needs none.
2. Fact-check ruling on Ep100's Netflix figure
   (IMPRECISE 1 in the register) and Ep96's "organised"
   spelling flag — both fold into those episodes' trim
   re-record passes at ~zero extra length; decide them
   together with ruling 1.
3. Visual-fix call: the §3 collision lists are the
   Dec 27 mechanism class — a gating fix at build time
   for Ep96–100 (Ep101 sampled clean and is excluded
   anyway).
4. Card regeneration for Ep96–100 (title-only, v2) —
   sequenced after ruling 1, since trims/splits can move
   positions and hues.
5. Timings call: Ep96–100 timings are base-model ASR;
   re-running with the small model on the Mac before
   the builds is his call (§1).
6. Records questions: sections.json marks Ep96–100
   "planned" though they are fully prepped, and their
   titles lack the "What is…?" form the rest of the
   series carries — his call whether to retitle (a
   retitle before first build costs nothing but the
   card regeneration already owed). The VM's stale
   pre-v2 CICP final (§1) can be replaced by the Mac
   master whenever records hygiene is next touched;
   CICP itself stays parked either way.
