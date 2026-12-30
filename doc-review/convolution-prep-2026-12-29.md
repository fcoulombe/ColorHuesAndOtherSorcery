# Convolution section prep — Ep115–119 (Dec 29, 2026)

Preparation only, per the standing pipeline order: census, length gate,
visual audit, fact check, staging packages for verified finals. No
narration changes, no re-records, no builds, no uploads. Mac read-only.
Companion files: `convolution-fact-check-2026-12-29.md` (this folder);
visual audit at `files/hidden_files/convolution-visual-audit-2026-12-29.md`
with frames in `files/hidden_files/convolution-visual-audit-frames-2026-12-29/`.

Section: Convolution (sections.json positions 115–119; anchor 119.1°).
Ep119 Bilateral Filter closes the 119-episode core. Filtering (Ep102–108)
is shelved by the owner's ruling and was NOT refreshed; its produced pair
(Mitchell Ep107, Lanczos Ep108) is already staged.

## 1. State census

All five folders exist on the VM and the Mac with complete inputs: four
rendered beat clips + plates, 4/4 final Rueful Umbrella takes in
`audio-umbrella/` (the `audio/` folders hold placeholders only — 1.0 s ck,
0-byte gb/sh/bf, 0.1 s ed — a trap for any future build script pointed at
the wrong folder), 9 subtitle files each, timings, scripts in 8
languages, panels, build scripts. HEADERS vs panels.TITLES: **all five
match** — the Reflection defect (HEADERS hardcoded from another episode)
is confined to Measurement; it does not occur here.

| Ep | Slug | Words | Beat clips (s) | Est./actual total | Cards | Timings |
|---|---|---|---|---|---|---|
| 115 | convolution-kernel | 794 | 333.10 | ~349.8 est. | STALE ×2 (below) | base (b1–2) + tiny (b3–4) |
| 116 | gaussian-blur | 779 | 344.03 | **360.733 BUILT** | v2 ✓ title-only | tiny |
| 117 | sharpening | 780 | 342.73 | ~359.4 est. | STALE ×2 | base |
| 118 | edge-detection | 791 | 353.47 | **370.167 BUILT** | v2 ✓ title-only | tiny |
| 119 | bilateral-filter | 799 | 337.43 | ~354.1 est. | STALE ×2 | base (b1–3) + tiny (b4) |

**Gaussian Blur and Edge Detection ARE BUILT — Mac-only finals.** The
old fleet records' canonical durations (Gaussian Blur 360.73 s, Edge
Detection 370.167 s) are these masters, not stale figures: both sit in
`episodes/<slug>/out/` on the Mac (joined Dec 27–28, 2026; copies also in
the Mac project-root `out/`), landscape + portrait, 8 subtitle tracks
each, and both appear in the Dec 28, 2026 hue-v2 verification table with
title-only v2 cards (gb intro/outro measured 282.0/281.9° vs the 283.6°
target; ed 200.3/200.3° vs 198.6°). The VM's own copies of both finals
are STALE pre-v2 joins (different md5s, numbered magenta cards —
gb VM landscape md5 `a65d7c48…` vs Mac `7c3c2e9f…`; ed VM `9d9eeb5b…` vs
Mac `e88d434d…`). The other three episodes were never built anywhere
(no `out/` on the VM; the Mac `out/` folders for ck/sh/bf do not exist).
Bilateral Filter has a chapters.md despite never being built (its fitted
starts derive from timings alone, consistent with the clip sums).

**Cards for the three unbuilt episodes are stale twice over — and the
two machines disagree.** All six card files (VM + Mac) print an episode
NUMBER (against the Dec 26, 2026 title-only ruling) and none matches its
v2 target (nominal 119.1° ck / 34.1° sh / 309.1° bf; expected measured
≈146.1 / 61.1 / 336.1): ck VM "Episode 104" green ≈150.9° / Mac "Episode
108" pink ≈338.4°; sh VM "Episode 106" ≈67.6° / Mac "Episode 110"
≈260.5°; bf VM "Episode 108" ≈338.4° / Mac "Episode 112" ≈171.7°. The
VM and Mac cards are different stale generations of the same episodes —
the folders' card states diverged at some Dec 21–23 sync point. All
three episodes' cards regenerate at build time; nothing to reconcile by
hand.

**Timings provenance (all Dec 21, 2026 fallbacks; the small model was
OOM-killed that day):** ck mixed base (beats 1–2) + tiny (beats 3–4);
gb tiny; sh base; ed tiny; bf base (beats 1–3) + tiny (beat 4). The two
built episodes were joined on tiny-model timings for gb/ed — their
embedded subtitle tracks nonetheless verify exactly against the episode
SRTs + 10.000 s (see §5), so the joins are internally consistent.

**Manifests** are all PREP-ONLY Dec 21, 2026 records (gb's beat-4 clip
was re-rendered Dec 23, 2026 after a make_clips.py broadcast bug —
`edges[..., None]` at beat-4 line 597; the gb/ed finals were joined
Dec 27–28 despite their manifests saying prep-only). All five script.md
headers carry stale Dec 21, 2026 positions ("Episode 107–111", the
125-episode map) — records drift, same class as the other Dec 21
sections.

## 2. Length gate — ALL FIVE OVER

Every episode exceeds the 5:00 ceiling and the ~660-word narration cap
(794 / 779 / 780 / 791 / 799 words). The two built episodes exceed it as
finished masters (360.733 s and 370.167 s — over by 60.7 s and 70.2 s);
the three unbuilt episodes estimate ~5:50–5:59 from their clip sums plus
the measured 16.70 s card delta (intro 10.00 + outro 6.70, taken from the
two built finals). Per the Dec 28, 2026 Context.md gate, nothing here
stages as a new upload without a trim or the owner's per-episode
override; the two built episodes' packages (§5) are assembled for the
record and flagged over-gate, exactly like Ep94's.

Trim sketches (whole-beat re-records of changed beats, Rueful Umbrella,
timings re-derived, subtitles regenerated in all tracks, cards
regenerated title-only v2, Dec 27 gating applied as HARD gates — these
episodes draw on RGB, where the alpha gate does not render):

- **Ep115 Convolution Kernel** (794 w, 2.38 w/s → target ~652 w,
  ~290 s): −55 w beat 4 (compress the border catalogue — keep extend
  and mirror in full, tighten wrap/skip), −45 w beat 3 (the four-grid
  walk-through repeats the drawn table), −25 w beat 1, −17 w beat 2.
  The beat-3 caption collisions and the beat-4 headline strike are in
  the redrawn beats' zones and get fixed by the same pass's gating.
- **Ep116 Gaussian Blur** (779 w, 2.27 w/s → target ~630 w, ~295 s):
  −50 w beat 2 (the box-ripple passage), −45 w beat 4 (the jobs
  catalogue), −35 w beat 3, −19 w beat 1. A rebuild also clears the
  beat-1 chip overflow and the header-cover (headline held back 3.0 s
  at every beat start). NOTE: this episode is BUILT and packaged —
  trimming it is the owner's explicit-ruling class (the Paint four
  precedent), not the unbuilt-trim pattern.
- **Ep117 Sharpening** (780 w, 2.28 w/s → target ~635 w, ~296 s):
  −55 w beat 4 (the deconvolution contrast), −40 w beat 3 (the dials),
  −30 w beat 2, −20 w beat 1. The redraw also fixes the section's worst
  collision cluster (beats 1, 2, 4) and the sentence-case in-clip
  headlines (bring to Title Case).
- **Ep118 Edge Detection** (791 w, 2.24 w/s — the section's slowest
  takes → target ~630 w, ~298 s): −60 w beat 3 (compress the ÷8 aside
  and the isotropy passage), −55 w beat 4, −25 w beat 1, −21 w beat 2.
  Also BUILT and packaged — owner's explicit-ruling class, like Ep116.
  The redraw fixes beats 1, 2, 3 and the severe beat-4 pipeline-label
  overflow.
- **Ep119 Bilateral Filter** (799 w, 2.37 w/s → target ~650 w,
  ~291 s): −55 w beat 2 (the two-Gaussian build-up), −40 w beat 4,
  −35 w beat 3, −19 w beat 1. Beat 4 carries the standing core-only
  close (§4): a trim pass touching beat 4 needs the owner's ruling on
  the close first — it cannot be trimmed around silently.

## 3. Visual audit — ALL FIVE FAIL the Dec 27 collision standard

15 confirmed collision sites + 4 borderline grazes, all the Dec 27
ungated class (these episodes predate the `hdr_gate` pattern). Full
register: `files/hidden_files/convolution-visual-audit-2026-12-29.md`.

- **Ep115** (3): beat-3 panel captions collide across panel borders in
  both the mid and settled states (×2 sites); beat-4 kernel grid strikes
  through the headline (the manifest's own noted item, verified).
- **Ep116** (1 + header-cover): beat-1 "Sigma" chip sub-line wider than
  its box, flush to the frame edge; beat-1-end curve graze (borderline).
  Plus the header-cover in the built final (§4).
- **Ep117** (5): beat-1 annotation over the headline; beat-2's end state
  stacks two headlines on each other, strikes the "Detail layer" label,
  clips "Sharpened — overshoot on purpos[e]" at the frame edge, and
  overlaps the "Identity minus a Gaussian" label; beat-4's closing
  lines overlap. Sentence-case in-clip headlines throughout (style
  flag).
- **Ep118** (5): beat-1 headline struck by the edge-map lines/circle;
  beat-2 caption strikes the Sobel grid's bottom row; beat-3 label
  clipped at the right edge; beat-4 pipeline labels overflow their
  boxes, collide with each other, and clip at the right edge (severe);
  beat-4-end caption edge-to-edge + headline graze (borderline ×2).
- **Ep119** (1): beat-4 caption runs into the fifth card box. Beat-1-end
  black panel (observation — consistent with an end fade) and a
  beat-2-end caption-band graze (borderline).

Construction register is the good news: all five episodes already build
their explanations as flat 2D diagrams and real computed demonstrations
on dark grounds — coarse, bold grids, true-profile constructions,
concept-true plates — matching the substance of the Dec 28 standards.
The failures are purely text layout, and every one sits in a beat the
trim sketches already touch or in the header-gate mechanism.

## 4. Standing items — verified in place, NOT fixed

1. **Bilateral Filter's core-only close.** Beat 4 ends, verbatim: "…That
   closes the convolution section: five episodes of small grids moving
   over pixels, each one somebody's answer to a picture that did not
   look right. And that is where the series ends. It began with the
   admission that colors are complicated; it ends with a filter that
   looks at the picture before it decides — which is what every episode
   along the way has really been about. That is the end of Color, Hues,
   And Other Sorcery. Thank you for watching." Under the 172 order
   Ep119 closes the CORE only (atlases + appendix follow). Counted as
   the fact check's one WRONG with full provenance in the register;
   stays on the rulings pile exactly as recorded.
2. **Gaussian Blur's beat-4 header-cover.** VERIFIED in the built final:
   at beat 4's start (266.9 s) the header pill "Where the Blur Earns
   Its Keep" covers the middle of the clip's own headline "The Default
   Blur of Image Software" for the pill's whole window (frames at
   267.2 / 268.5 s; clear by 270.0 s). Not beat-4-specific — beat 1's
   start shows the identical cover (pill over "The Box Blur — Every
   Neighbor Gets the Same Vote", 11.0 s); Edge Detection beat 1, whose
   clip opens headline-free, has no cover. The original observation's
   written record was not found in the gb manifest, the Dec 27 audit,
   the subsection-title audit or the CHAOS topic file — this prep
   supplies the frame-level verification directly. Fix path (headline
   held back 3.0 s under the pill) rides the Ep116 trim/rebuild, which
   is the owner's ruling class.

## 5. Staging packages — 2 assembled (both flagged OVER-GATE)

Under `files/publishing/staging/convolution-section/`:

- **ep116-gaussian-blur/** — Mac landscape master copied via scp and
  md5-verified (`7c3c2e9f365bfb2801d6d67bb08399d3`, 360.733 s, 8
  embedded subtitle tracks), thumbnail.png (card settled frame, 6.5 s,
  1280×720), description.txt, subtitles/ with all 16 files. **360.733 s
  is 60.7 s over the gate — package assembled for the record; staging
  it needs the owner's override or the §2 trim.**
- **ep118-edge-detection/** — same construction (Mac master md5
  `e88d434d1af41c09a7b43cd841093f0f`, 370.167 s, 8 tracks).
  **70.2 s over the gate — same flag.**

Subtitle derivation verified two ways for both episodes: the finals'
embedded EN tracks equal the episode EN SRTs + 10.000 s exactly (101
and 105 cues), and each episode folder's own en.studio.srt equals the
same shift; the other seven studio files were derived by the identical
+10.000 s shift, closing the EN-only packaging gap at packaging time.

Descriptions use MEASURED chapter starts (see §6): Ep116 chapters
0:00 / 0:10 / 1:28 / 2:59 / **4:27**; Ep118 chapters 0:00 / 0:10 /
1:28 / 2:49 / **4:27**. Chains: Ep116 Previous → Ep115 and Next → Ep117
(placeholders — both unbuilt); Ep118 Previous → Ep117 and Next → Ep119
(placeholders). The section's outer chain ends reconcile as: Ep114 TAA
→ Ep115 (Convolution's first package will carry it) and Ep119 → Ep120
CIELAB (Color Spaces atlas placeholder — the atlas is not commissioned;
the link stays a placeholder until the owner rules on the atlas).

No packages for Ep115/117/119 — no finals exist.

## 6. Census contradictions and records defects

1. **Built vs fleet records — RESOLVED, not a contradiction:** the old
   records' Gaussian Blur 360.73 s / Edge Detection 370.167 s are real
   built Mac masters (Dec 27–28, 2026 joins, v2-verified), absent from
   the VM. Anyone reading the VM alone would conclude all five episodes
   are unbuilt; two are built, Mac-only.
2. **VM finals for gb/ed are stale pre-v2 joins** (numbered magenta
   cards, different md5s from the Mac masters at identical durations).
   Records hygiene: replace the VM copies with the Mac masters (same
   class as the Ep78/CICP VM-copy items already on the pile).
3. **chapters.md last-chapter starts are wrong against the finals in
   both built episodes:** gb lists beat 4 at 4:17 — measured 4:26.9
   (embedded first cue 00:04:26,878); ed lists beat 4 at 5:03 —
   measured 4:27.3 (5:03 is the Canny-assembly sentence mid-beat, cue
   at 00:05:02,959). The earlier chapters in both files check out.
   Package descriptions use the measured starts; the chapters.md files
   themselves are untouched (prep only).
4. **Card generations diverged between machines** for ck/sh/bf (§1) —
   different stale numbers AND hues on VM vs Mac for the same episode.
5. **Manifests under-report state:** all five still say PREP-ONLY
   (Dec 21, 2026) although gb/ed were built Dec 27–28 and gb's beat-4
   clip was re-rendered Dec 23. Bilateral Filter has a chapters.md
   despite never being built.
6. Edge Detection's pt-pt subtitle file is byte-identical to its pt-br
   (the manifest's own tolerated note) — the pair is not genuinely
   distinct, against the one-label-per-language rule's pt exception
   terms. Noted, not fixed.

## 7. Fact check — summary

**98 claims: 96 CORRECT · 1 IMPRECISE · 1 WRONG.** Register:
`convolution-fact-check-2026-12-29.md`. Per episode: Ep115 19/19 ·
Ep116 19/19 · Ep117 19 + 1 IMPRECISE (beat 2's "an identity minus a
Gaussian" drops the amount coefficients — it follows the source
article's own compressed phrasing) · Ep118 21/21 (the Sobel–Feldman
1968 claim web-verified against Sobel's own 2014 history) · Ep119
18 + 1 WRONG (the standing core-only close, §4). The bilateral paper
claims (Tomasi & Manduchi 1998; Durand & Dorsey 2002) were web-verified
Dec 30, 2026. All cross-references check out at the current 172 order —
this section's internal pointers survived the renumbers intact.

## 8. Readiness

| Ep | State | Gate | Visual | Package |
|---|---|---|---|---|
| 115 Convolution Kernel | inputs only | OVER (~349.8 s est.) | FAIL (3) | — |
| 116 Gaussian Blur | BUILT (Mac) | OVER (360.733 s) | FAIL (1 + header-cover) | assembled, over-gate flag |
| 117 Sharpening | inputs only | OVER (~359.4 s est.) | FAIL (5) | — |
| 118 Edge Detection | BUILT (Mac) | OVER (370.167 s) | FAIL (5) | assembled, over-gate flag |
| 119 Bilateral Filter | inputs only | OVER (~354.1 s est.) | FAIL (1) | — |

Next step when commissioned: one trim/build program for the section —
the three unbuilt episodes under the Dec 29, 2026 trim pattern, and
Ep116/Ep118 presented to the owner as built-over-gate rebuilds (Paint
precedent), with the Ep119 close ruling asked alongside the Ep119 trim,
since its beat 4 cannot be re-recorded around the close.
