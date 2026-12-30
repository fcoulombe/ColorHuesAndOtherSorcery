# Image Codecs Section Preparation — Ep89–95 (Dec 29, 2026)

Prepared under the owner's Dec 29, 2026 standing instruction ("keep
going and building episodes"), following the Screens, Projectors,
Paint and Measurement preparation programs of the same day.
Preparation only: no narration changed, nothing re-recorded,
nothing rebuilt, nothing uploaded. Companion register:
`image-codecs-fact-check-2026-12-29.md` (221 claims — 219 correct ·
1 imprecise · 1 wrong; the one wrong is Ep94's RGBM handoff,
itemized there). Mac use this pass was read-only except for
copying the three canonical masters out for the staging packages —
other build programs were running on the Mac concurrently.

## 1. State census — three built, four prep-ready (never built)

- **Ep93 RGBM, Ep94 OpenEXR and Ep95 BC6H are built.** Landscape +
  portrait finals exist on the Mac (canonical) and on the VM, all
  with **8 subtitle streams**: RGBM 291.600 s, OpenEXR 343.700 s,
  BC6H 283.833 s. **Census contradiction: the Mac and VM copies
  are NOT the same files** — durations and track counts match to
  the frame, but every md5 differs (RGBM Mac `ddbb76f9…` vs VM
  `66100256…`; OpenEXR `0b83a871…` vs `5cd0b7fd…`; BC6H
  `cc9ea412…` vs `9e107efc…`). The Mac finals (Dec 28, 2026 joins)
  govern; the staging packages below carry the Mac files,
  md5-verified after transfer. Their old staged uploads no longer
  exist on the channel (per the standing records) — these episodes
  will need fresh staging when the owner reaches the section.
- **Ep89–92 have never been built.** No `out/` finals exist on
  either machine. Like Screens Ep67–73, Projectors Ep75–77 and
  Measurement Ep84–88, production stopped after inputs under the
  Dec 21, 2026 prep-only ruling: every input is complete — 4/4
  recorded Rueful Umbrella takes, 9 subtitle files (8 tracks +
  studio EN), 7 translated scripts, panels/build scripts,
  chapters — and **the four beat clips are rendered, but they
  exist only on the Mac**: the VM `clips/` folders for these four
  episodes hold their cinematic plates only (fundamentals carries
  three: printwall, sky, stage). The VM is therefore not a
  complete mirror for Ep89–92; the Mac folders are. Finishing each
  is mechanical once the rulings below land: `clean_all.py <slug>`
  then `build_all.py <slug>` on the Mac.
- **Records contradiction (sections.json):** Ep89–92 carry
  `"status": "planned"` in sections.json while their folders hold
  complete, verified production inputs and rendered clips — they
  are prepped, not merely planned. Only Ep93–95 are marked
  "produced", which the census confirms.
- **Timings provenance:** Ep89–92 `timings.json` files are the
  faster-whisper **base** model fallback (their `source` field
  says so; the small model was repeatedly OOM-killed under the
  Dec 21, 2026 VM production load — the same state as the
  Projectors episodes, better than Measurement's estimated
  timings). Ep93–95 timings are the small model proper. Sentence
  counts match the scripts. If the owner wants small-model
  timings for Ep89–92, they should be re-run on the Mac before
  the builds — his call, §5.
- **Cards:** Ep93–95 are title-only with v2 hues, verified from
  the settled card frames (measured accents: RGBM ≈84.9° vs
  expected ≈81.7°, OpenEXR ≈216.5° vs ≈219.2°, BC6H ≈357.9° vs
  ≈356.7° — all within tolerance of the section anchor 224.7°
  golden-angle table). **Ep89–92 cards are stale twice over**:
  verified from the VM `intro-card.mp4` settled frames, they
  print episode numbers from an older order — "Episode 84"
  (Fundamentals), "85" (TGA/JPEG/PNG), "86" (Hardware), "87"
  (BC7) — violating the Dec 26 title-only rule, and their
  measured accents (≈283.5° / 57.2° / 197.7° / 330.2°) are the
  Dec 21 per-number generation (hue(45)–hue(48) of that order),
  matching no v2 target (nominal 224.7° / 2.2° / 139.7° / 277.2°).
  None of the four was among the episodes re-keyed in the
  Dec 28 v2 pass. Regeneration was deliberately NOT done here:
  if the owner rules trim/split, positions and hues change again.
  (Ep89–92 titles also lack the "What is…?" form in sections.json
  — a records question for the owner, §5, not changed here.)

## 2. Length gate (Context.md) — five OVER

Built finals measured; unbuilt estimates = Mac beat-clip sums +
17.0 s of cards (the delta measured exactly on built siblings).

| Episode | Basis | Final / est. | Over by | Words |
|---|---|---|---|---|
| Ep89 Image Codec Fundamentals | beats 339.4 s | ~5:56 (356 s) | ~56 s | 789 |
| Ep90 TGA/JPEG/PNG | beats 348.5 s | ~6:06 (366 s) | ~66 s | 791 |
| Ep91 Hardware Image Codecs | beats 313.7 s | ~5:31 (331 s) | ~31 s | 783 |
| Ep92 BC7 | beats 344.1 s | ~6:01 (361 s) | ~61 s | 806 |
| Ep93 What is RGBM? | built | 291.600 s ✓ | — | 649 |
| Ep94 What is OpenEXR? | built | **343.700 s** | ~44 s | 790 |
| Ep95 What is BC6H? | built | 283.833 s ✓ | — | 643 |

Ep89–92 and Ep94 are ~790-word template episodes (783–806 words,
every one over the ~660-word hard cap). Ep94's 343.700 s is the
with-cards final — the standing record's 5:44 figure is confirmed
as the finished episode, and it is over the gate: it may not be
staged without the owner's per-episode override or a trim +
rebuild. Nothing may be built or staged over 5:00 on the
recorded-fleet exception (Context.md gate).

### Trim sketches (proposals only — no action taken)

At each episode's measured narration rate, landing ≤5:00 means
cutting to the word targets below. Trims preferred throughout: a
split renumbers everything after it in the 172 order.

- **Ep89 Fundamentals — cut ~130 w → ~659.** Beat 2's walk down
  the quality line and beat 4's recipe both restate beats 1–3;
  the recipe compresses to its four steps without the second
  explanation of entropy coding.
- **Ep90 TGA/JPEG/PNG — cut ~150 w → ~641** (deepest with Ep92).
  Beat 4 is a full recap of beats 1–3 and compresses hardest;
  beat 1's Targa-afterlife passage tightens to the one plain
  reason.
- **Ep91 Hardware Codecs — gate cut ~80 w → ~703; cap-respecting
  cut ~125 w → ~658** (the section's lightest overage). Beat 4's
  ASTC footprint tour lands the dial point with fewer steps;
  beat 1's framing tightens.
- **Ep92 BC7 — cut ~143 w → ~663.** Beat 2's budget tour and
  beat 3's three-way argument overlap; one of the two
  explanations of the endpoints/indices trade compresses away.
- **Ep94 OpenEXR — cut ~130 w → ~660** (a finished master: the
  ruling is override-and-stage vs trim-and-rebuild). Beat 2's
  channel catalogue and beat 4's compression shelf both
  compress; **decide together with the owner's ruling on the
  beat-4 RGBM handoff (fact-check register, WRONG 1)** so any
  re-record lands in one pass.

Any trim means whole-beat re-records (standing rule) — the owner's
call per episode: trim, split, or override.

## 3. Visual audit — Dec 28, 2026 standards, frame-sampled

Method: Ep89–92 sampled inside each Mac beat clip (0.02 / 0.3 /
0.6 / 0.97 of every beat, 16 frames per episode plus the earlier
0.25 / 0.5 / 0.95 pass); Ep93–95 sampled from the landscape finals
at nine points across each episode. Portrait forms of Ep93–95
were not separately audited this pass; Ep89–92 portraits cannot
exist until a build. **Plates pass where they appear** — the
print-wall / darkroom / GPU / macro plates and the produced
episodes' courtyard, studio and sunset plates carry their
subjects. All constructions are flat 2D on clean dark panels —
no pseudo-3D anywhere in the section. **Every failure is a text
collision of the Dec 27 known class in its pre-fix form** (these
episodes were built or prepped Dec 20–21, 2026, before the
HDR_CLEAR gating fix): header pills and closing lines sharing one
anchor without gating, chip sub-lines wider than their chips, and
centre-anchored lines running off the frame edge. Fixable by the
same mechanism; audit only here. Two spelling flags ride along
(§3 end).

- **Ep89 Fundamentals — FAIL (3):** beat 2 end — the line "Encode
  the decoded picture again — lose a little more" sits ON the
  encode-step tiles it annotates. Beat 3 — the gold line
  "Compression is not magic" strikes through the headline "Lossy
  adds a third lever: perception" in two sampled frames. Beat 4
  end — the red "Quantize — the lossy step" and cyan "Entropy
  coding — lossless" closing lines overlap each other, and the
  entropy card's footer text runs off the right frame edge.
- **Ep90 TGA/JPEG/PNG — FAIL (5, worst of the unbuilt four):**
  beat 1 — the "Run-length encoding" header pill doubles the
  headline "One optional trick: run-length encoding" at the same
  anchor. Beat 2 — "Baseline JPEG works the shared recipe"
  strikes through the ISO/IEC chip row; the Cb/Cr channel labels
  garble together ("…difference channels, subsampled" overlapped);
  the zigzag passage's bottom line is clipped at the left edge;
  beat 2 end — the headline is overlapped by the "Discrete cosine
  transform" pill and the "Sixty-four coefficients…" line runs
  off the right edge. Beat 3 — the GIF–LZW chip's sub-line ("End
  of 1994: Unisys asks royalties on its patent") is wider than
  its chip and spills past both edges.
- **Ep91 Hardware Codecs — FAIL (4):** beat 1 — the gold sub-line
  "The texture never gets decoded into memory at all" strikes
  through the headline "The GPU refuses the file formats' deal"
  in three sampled frames. Beat 2 — the bottom line is clipped
  at the left edge ("…ocks — four texels by four"); the "Random
  access" chip lands on the live bottom lines, and the red line
  "The price: a hard block cannot borrow bits from an easy one"
  strikes through the white line above it. Beat 4 end — the
  closing line "The desktop BC family made the opposite bet…"
  strikes through the three-chip row (rate dial / OpenGL ES 3.2 /
  Vulkan).
- **Ep92 BC7 — FAIL (4):** beat 1 — the "Uncompressed … 32 bits
  per texel" row is clipped at the right edge. Beat 4 — the "One
  subset" card's sub-line spills past its card into the next
  card's zone; the "Separate" row's text runs off the card's
  right edge mid-sentence; the closing chip row collides —
  "Precise endpoints" and "Honest alpha" chips overlap and their
  labels garble together.
- **Ep93 RGBM — NEAR-PASS (1 borderline):** the sampled finals
  are the cleanest in the section; the only instance is beat 1's
  header pill ("HDR in an Eight-Bit Texture") sitting on the
  beat's own opening line ("HDR data — values well past one") at
  the sampled frame — the known class in mild form.
- **Ep94 OpenEXR — FAIL (2):** beat 1 — the header pill ("A
  Format from a Film Studio") strikes through the opening line
  "Half float needed a home on disk." Beat 2 start — the pill
  ("As Many Channels as the Work Needs") overlaps the headline
  "A file is not limited to four channels," garbling its first
  words.
- **Ep95 BC6H — FAIL (2 + 1 partial):** beat 1 — the header pill
  ("A Format Built for HDR") strikes through the line "The same
  HDR texture, two very different prices." Beat 3 — the line
  "Bandwidth saving matters as much" runs behind the R/G/B chips
  at the right edge and is partly covered.
- **Spelling flags (wording calls, not rendering bugs):** drawn
  on-screen text uses British spellings in two produced episodes
  — Ep93's "two neighbouring texels" and Ep95's "BC6H is colour
  only" — against the standing American-"color" show-text rule.
  The narrations themselves say "neighboring"/"color" correctly
  in Ep95's case; the drawn strings are production-source fixes
  whenever the owner orders a pass.

## 4. Staging packages

Assembled under `files/publishing/staging/image-codecs-section/`
for the three built episodes — each holds the **Mac-canonical**
landscape master (transferred this pass, md5-verified against the
Mac: Ep93 `ddbb76f968f053872d18f19c5190c28b`, Ep94
`0b83a87120979de05247747d2e09d73f`, Ep95
`cc9ea412448d49e9da3191628af2f533`), 16 subtitle files (8 plain +
8 studio; Ep94's seven non-EN studio files were derived by the
established +10.000 s shift and verified against its existing EN
studio file), `thumbnail.png` (card frame at 6.5 s from the
master — title-only, v2), and `description.txt` reconciled to the
172 order (Ep92 → Ep93 → Ep94 → Ep95 → Ep96, un-uploaded
neighbours on the master-playlist placeholder, per prior
sections' practice).

- `ep93-rgbm/` — 291.600 s, 8 tracks. **Staging-ready.**
- `ep94-openexr/` — 343.700 s, 8 tracks. **Package assembled but
  NOT stageable**: over the gate (§2) until the owner rules
  override or trim.
- `ep95-bc6h/` — 283.833 s, 8 tracks. **Staging-ready.**
- **Ep89–92 packages cannot be assembled** — no masters exist.
  They unblock in order: (1) owner's length-gate rulings (§2),
  (2) card regeneration (title-only, v2 hues, §1), (3) first
  build, (4) package.

Nothing was uploaded. Staging dispatch goes through the parent
agent on the owner's word or the standing staging rule.

## 5. What the owner is owed (one pile, his order)

1. Length-gate rulings for Ep89–92 and Ep94: trim / split /
   override, per §2 (Ep94's pairs with the handoff ruling,
   item 2).
2. Fact-check ruling on Ep94's RGBM handoff (WRONG 1 in the
   register; a corrected draft already exists in the rulings
   pile) and Ep95's "pair of episodes" phrasing (IMPRECISE 1) —
   both standing items, re-verified in place this pass.
3. Visual-fix call: the §3 collision lists are the Dec 27
   mechanism class — a gating fix pass is available (Ep93–95 by
   re-render + re-join without narration change; Ep89–92 at
   build time, before first staging). The two British-spelling
   drawn strings (Ep93/Ep95) fold into the same pass.
4. Card regeneration for Ep89–92 (title-only, v2) — sequenced
   after ruling 1, since trims/splits can move positions/hues.
5. Timings call: Ep89–92 timings are base-model ASR; re-running
   with the small model on the Mac before the builds is his
   call (§1).
6. Records questions: sections.json marks Ep89–92 "planned"
   though they are fully prepped, and their titles lack the
   "What is…?" form the rest of the series carries — his call
   whether to retitle (a retitle before first build costs
   nothing but the card regeneration already owed).
