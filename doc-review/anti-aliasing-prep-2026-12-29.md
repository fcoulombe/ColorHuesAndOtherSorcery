# Anti-Aliasing Section Preparation — Ep109–114 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 standing instruction
("keep going and building episodes"), following the Screens,
Projectors, Paint, Measurement, Image Codecs and Video Codecs
preparation programs of the same day. Preparation only: no
narration changed, nothing re-recorded, nothing rebuilt,
nothing uploaded. Companion register:
`anti-aliasing-fact-check-2026-12-29.md` (103 claims —
98 correct · 1 imprecise · 4 wrong). Mac use this pass was
read-only (census probing only). **Filtering (Ep102–108) is
shelved on the owner's ruling and was given no prep refresh**,
per the brief.

## 1. State census — five prep-ready (never built), one setup-only

- **Ep109–111 and Ep113–114 have never been built.** No `out/`
  finals exist on the Mac or the VM for aliasing,
  supersampling, msaa, fxaa or taa. Like Screens Ep67–73,
  Projectors Ep75–77, Measurement Ep84–88, Image Codecs
  Ep89–92 and Video Codecs Ep96–100, production stopped after
  inputs under the Dec 21, 2026 prep-only ruling: every input
  is complete and verified on both machines — 4 rendered beat
  clips each (1280×720), 4/4 recorded Rueful Umbrella takes
  (in both `audio/` and `audio-umbrella/`), 9 subtitle files
  (8 tracks + studio EN), 7 translated scripts, panels/build
  scripts, chapters. Mac and VM beat-clip durations agree to
  the frame on 19 of the 20 clips — the one exception is the
  census contradiction below. Finishing each is mechanical
  once the rulings in §6 land: `clean_all.py <slug>` then
  `build_all.py <slug>` on the Mac.
- **Census contradiction — the Mac's supersampling beat 3
  clip is a corrupt stub.** The VM's
  `episodes/supersampling/clips/beat3.mp4` is 58,706,834 bytes
  (58.7 MB), md5 `457e6645…`, and probes cleanly at 83.433 s.
  The Mac's copy is 1,310,768 bytes, md5 `22556089…`, and
  ffprobe rejects it ("moov atom not found"). This is the
  standing sync blind spot in its known form: beat 3 is one
  of the nine clips over the 50 MB sync limit (with the four
  OIT and four screen-door clips), whose manifest entries are
  intentionally left stale pending an alternative transfer.
  Every other clip in the section matches across machines
  (durations to the frame; the supersampling beats 1/2/4 file
  sizes are byte-identical). Before any Supersampling build,
  the good VM clip must reach the Mac by a working path —
  the build cannot run from the Mac's copy, and a build run
  without noticing would fail or, worse, join a 1.3 MB stub.
  Recorded here; no transfer attempted in this prep.
- **Ep112 Alpha-to-Coverage has no folder on either
  machine** — verified directly: `episodes/alpha-to-coverage/`
  does not exist on the VM or on the Mac, exactly as the
  Video Codecs prep's HEADERS sweep found. Its entire
  existence is the sections.json entry (position 112, after
  MSAA) plus the Dec 23, 2026 setup records. That matches its
  standing state: structural setup only, drafting and
  production NOT commissioned (the owner's standing exclusion
  covers it alongside the camera trio, both atlases and the
  appendix). There is nothing to census, audit or package,
  and nothing in this prep commissions anything for it.
- **Timings provenance:** all five prepped episodes'
  `timings.json` files are the faster-whisper **base** model
  fallback (their `source` fields say so; the small model was
  OOM-killed under the Dec 21, 2026 VM production load — the
  same state as the Projectors, Image Codecs and Video Codecs
  unbuilt episodes, better than Measurement's estimated
  timings). Sentence counts match the scripts (Aliasing
  13/12/12/12, Supersampling and MSAA per their manifests,
  FXAA 9/12/11/11, TAA per script).
- **Cards:** all five are stale twice over, verified from
  the settled frame (6.5 s) of each folder's `intro-card.mp4`
  (frames in the visual-audit folder): every card prints an
  episode number from a superseded map — "Episode 98"
  (Aliasing), "99" (Supersampling), "100" (MSAA), "102"
  (FXAA), "103" (TAA) — violating the Dec 26 title-only rule,
  and none carries its v2 hue (measured accents ≈40° / 185° /
  315° / 232° / 14° against v2 targets for anchor 312.8°
  golden-angle positions 1/2/3/5/6, nominal 312.8° / 90.3° /
  227.8° / 142.8° / 280.3°, expected measured ≈339.8° /
  117.3° / 254.8° / 169.8° / 307.3°). None of the five was
  among the 79 episodes re-keyed in the Dec 28 v2 pass.
  Regeneration was deliberately NOT done here: if the owner
  rules trim/split, positions and hues are recomputed then.
  (Records note: the script.md headers still carry the
  Dec 21, 2026 positions, Ep99–103, and sections.json marks
  all six section entries "planned" though five are fully
  prepped — the same records question as Ep89–92 and
  Ep96–100, §6, not changed here.)

## 2. Length gate (Context.md) — all five prepped episodes OVER

Estimates = beat-clip sums + ≈17.0 s of cards (the delta
measured exactly on built siblings); each cross-checks
against the episode's own chapters.md fitted starts within
~2 s. Ep112 has no inputs and no estimate.

| Episode | Beats sum | Final / est. | Over by | Words |
|---|---|---|---|---|
| Ep109 What is Aliasing? | 333.8 s | ~5:51 (350.8 s) | ~51 s | 798 |
| Ep110 What is Supersampling? | 346.1 s | ~6:03 (363.1 s) | ~63 s | 801 |
| Ep111 What is MSAA? | 344.7 s | ~6:02 (361.7 s) | ~62 s | 794 |
| Ep112 What is Alpha-to-Coverage? | — | no inputs exist | — | — |
| Ep113 What is FXAA? | 324.2 s | ~5:41 (341.2 s) | ~41 s | 789 |
| Ep114 What is TAA? | 347.1 s | ~6:04 (364.1 s) | ~64 s | 788 |

All five are ~790-word template episodes over the ~660-word
hard cap (788–801 words). Nothing may be built or staged over
5:00 without the owner's per-episode override.

### Trim sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00
means cutting to the word targets below. Trims preferred
throughout: a split renumbers everything after it in the
172 order.

- **Ep109 Aliasing — gate cut ~121 w → ~677; cap-respecting
  cut ~138 w → ~660.** Beat 2's phone-footage catalogue and
  beat 4's audio paragraph each compress by a sentence or
  two, and beat 1's closing restatement ("Notice what the
  grid never does…") tightens. The beat-2 re-record a trim
  implies is also where the fact check's one imprecise item
  (the rolling-shutter cousin, register IMPRECISE 1) would
  land if the owner rules on it — decide them together.
- **Ep110 Supersampling — cut ~146 w → ~655.** Beat 1
  describes the method twice (per-pixel samples, then the
  double-size render as "the same arithmetic") — one pass
  suffices; beat 3's catalogue of aliasable details and
  beat 4's invoice each shed their restatements of beat 1's
  cost point.
- **Ep111 MSAA — cut ~142 w → ~652.** Beat 2 is the fattest
  beat in the section (248 w): the shared-edge passage and
  the interior-pixel passage each compress; beat 3's cost
  recap restates beat 2 and tightens. **Decide together with
  the fact-check rulings on beat 4** (register WRONG 2, the
  FXAA-next close, and WRONG 3, the stale citation): beat 4
  is not the natural trim target, so if the owner wants
  those lines fixed, the re-record list grows by one beat —
  his call, priced here so it can be taken with the trim
  ruling.
- **Ep113 FXAA — gate cut ~100 w → ~689; cap-respecting cut
  ~129 w → ~660 (lightest in the section).** Beat 2 (250 w)
  compresses its edge-walk walkthrough; beat 3's
  photograph/cutscene aside tightens by a sentence.
- **Ep114 TAA — cut ~146 w → ~642 (deepest with Ep110).**
  Beat 1's two-techniques preamble compresses (the formal
  name and the two showcases stay); beat 3's
  cross-examination passage tightens its depth/colour
  checks to one pass; beat 4's recap sheds its restatements.
  The stale "Episode One Hundred Two" citation sits in
  beat 1 (register WRONG 4), inside the trim sketch — a
  fix, if ruled, lands in the same re-record at ~zero extra
  length.

Any trim means whole-beat re-records (standing rule) — the
owner's call per episode: trim, split, or override. Ep112
needs no ruling: it is uncommissioned and stays that way
until he says otherwise.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: 80 frames extracted from the beat clips at 0.4 s /
3.2 s / mid / end−1.5 s of every beat (16 per episode) plus
each card's settled frame; 20 frames viewed at full 1280×720
covering every beat's mid and end states. Portrait forms of
Ep109–114 cannot exist until a build. Full findings with
frame evidence:
`files/hidden_files/anti-aliasing-visual-audit-2026-12-29.md`
(frames in the sibling
`anti-aliasing-visual-audit-frames-2026-12-29/` folder).

**No plates exist in this section** — every beat is a
construction, and all constructions are flat 2D on clean
dark panels, coarse and bold: no pseudo-3D anywhere, nothing
for the Dec 28 Optics standard to object to. **Every failure
is a text collision of the Dec 27 known class in its pre-fix
form** (these episodes were prepped Dec 21, 2026, before the
HDR_CLEAR gating fix): text drawn at natural width regardless
of its chip or the frame edge, chip sub-lines spilling over
chip borders, captions striking through diagram rows. Fixable
by the same mechanism at build time; audit only here.

- **Ep109 Aliasing — PASS in samples.** All four beats clean:
  contained chips, captions clear of the diagrams.
- **Ep110 Supersampling — FAIL (2 sites + 2 borderline):**
  beat 4's "Next episode: MSAA" chip sits on the sampling
  grid with its sub-line struck through by the grid's top
  border, and the closing caption strikes through a row of
  sample dots (the grid runs past the frame's bottom edge);
  borderline grazes in beats 2 and 3.
- **Ep111 MSAA — FAIL (7 sites, worst in section):** beat 2's
  "Five of eight covered…" line runs off the right frame edge
  (both sampled states) and its "Deep inside one triangle"
  chip sub-line spills over the chip border; beat 3's
  annotation line is struck through by the cost bar it
  crosses; beat 4's end frame stacks four — a line clipped
  at the right edge, a caption running under the stacked
  chips, two chip sub-lines spilling over their borders —
  plus the brick-wall drawing protruding past its panel's
  left border.
- **Ep112 Alpha-to-Coverage — NOT AUDITABLE:** no folder,
  no clips, no cards exist.
- **Ep113 FXAA — PASS in samples.** Panels, slider and
  labelled strips all contained.
- **Ep114 TAA — FAIL (2 sites):** beat 1's "Halo: Reach"
  chip title is wider than its chip and spills past its
  border; beat 2's left caption runs off the left frame
  edge, starting mid-word.

## 4. HEADERS sweep — the Measurement defect does NOT recur

Prompted by the Measurement build (Dec 29, 2026), the Video
Codecs prep swept `build_umbrella.py` HEADERS against
`panels.py` TITLES across the remaining sections, including
this one. Re-verified directly in this pass for all five
folders that exist: **aliasing, supersampling, msaa, fxaa
and taa all match** — HEADERS identical to panels TITLES in
every file. alpha-to-coverage has no folder and therefore no
build_umbrella.py or panels.py to sweep — the sweep's one
absence, consistent with §1. The Reflection-copy defect
remains confined to the already-fixed Measurement five.
Nothing was fixed here; there was nothing to fix.

## 5. Staging packages

**None assembled** — no verified finals exist for any of the
six episodes, so there is nothing to package:

- Ep109–111 and Ep113–114 packages unblock in order:
  (1) owner's length-gate rulings (§2), (2) card regeneration
  (title-only, v2 hues, §1), (3) first build — with the
  supersampling beat-3 transfer (§1) landed before Ep110's
  build, (4) package.
- Ep112 has no inputs at all and is excluded from any build
  or staging program on the owner's standing ruling.

When packages exist, their description.txt chains reconcile
as: Ep108 Lanczos Resampling → Ep109 (Ep108 is staged
unlisted in the Filtering playlist; Filtering itself stays
shelved — the chain is a description line, not a Filtering
re-opening) and Ep114 → Ep115 Convolution Kernel placeholder.

Nothing was uploaded. Staging dispatch goes through the
parent agent on the owner's word or the standing staging
rule.

## 6. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep109–111, Ep113 and Ep114:
   trim / split / override, per §2. (Ep110's build
   additionally waits on the beat-3 clip transfer, item 5.)
2. Fact-check rulings, decided with ruling 1 so fixes land
   in the same re-record passes: the three falsified
   "Episode One Hundred Two" citations (Ep110 beat 3,
   Ep111 beat 4, Ep114 beat 1 — Aliasing is Ep109; all three
   already catalogued in the Dec 26 xref audits, still
   falsified at the current position); **the standing
   MSAA-close item (Ep111 beat 4: FXAA promised next,
   Alpha-to-Coverage intervenes)** — recorded in place,
   untouched, exactly as the rulings pile has it; and
   Ep109's rolling-shutter cousin (IMPRECISE 1).
3. Visual-fix call: the §3 collision lists are the Dec 27
   mechanism class — a gating fix at build time for
   Ep110, Ep111 and Ep114 (Ep109 and Ep113 sampled clean).
4. Card regeneration for the five (title-only, v2) —
   sequenced after ruling 1, since trims/splits can move
   positions and hues.
5. Transfer call: the VM's good supersampling beat-3 clip
   (58.7 MB) needs a working path to the Mac before Ep110
   builds — the same alternative-transfer question already
   standing for the other eight >50 MB clips.
6. Timings call: the five episodes' timings are base-model
   ASR; re-running with the small model on the Mac before
   the builds is his call (§1).
7. Records questions: sections.json marks all six entries
   "planned" though five are fully prepped, and the five
   script.md headers still carry their Dec 21, 2026
   positions (Ep99–103). No action proposed on Ep112's
   status: it stays setup-only until he commissions it.
