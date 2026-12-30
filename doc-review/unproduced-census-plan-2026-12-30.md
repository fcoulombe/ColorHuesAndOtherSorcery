# Unproduced Episodes — Census + Production Plan (Dec 30, 2026)

Commission: owner, Dec 30, 2026, 10:44 EST — "Keep producing what you haven't
produced." This pass is PREPARATION ONLY: census + plan. No drafting, recording,
builds, or uploads were done.

Scope: Ep112 Alpha-to-Coverage · Color Spaces and Models atlas (Ep120–133) ·
Blend Modes atlas (Ep134–158) · Color in Software appendix unproduced thirteen
(Ep159–171). Ep172 OpenColorIO is produced and carried over as the appendix
finale — out of scope except as a chain neighbour. All titles/slugs/numbers
resolved through `files/build-tools/sections.json` (current 172-episode order).

State key: **ready-to-produce** = full input set exists (script, panels, takes,
clips, cards) · **draft-exists** = a narration script draft exists · **setup-only**
= a stub folder / sections.json stub exists, nothing more · **nothing** = no
folder, no draft.

## Counts by state

| Section | Episodes | Ready | Draft | Setup-only | Nothing |
|---|---|---|---|---|---|
| Ep112 Alpha-to-Coverage | 1 | 0 | 0 | 0 | **1** |
| Color Spaces and Models (120–133) | 14 | 0 | 0 | 0 | **14** |
| Blend Modes (134–158) | 25 | 0 | 0 | **5** | **20** |
| Color in Software appendix (159–171) | 13 | 0 | 0 | **13** | 0 |
| **Total** | **53** | **0** | **0** | **18** | **35** |

No unproduced episode has a script draft of its own, and none is
ready-to-produce. Shared source material exists for parts of the Blend Modes
atlas and for six of the thirteen appendix episodes (detailed below) — that
material lowers the authoring load but does not change any episode's state.

Records hygiene note: the stub.md headers carry STALE numbers from their setup
passes (appendix stubs read "Ep148–161", the five blend stubs read "Ep147–151").
Current numbers are +11 (appendix) and +7 (blend five) after the Dec 28, 2026
Cameras splits. Numbers live only in sections.json and the TOC; fix the stub
headers whenever each folder enters production.

---

## 1. Ep112 — What is Alpha-to-Coverage? (Anti-Aliasing, position 4 of 6)

| Ep | Slug | Folder | Script | Panels | Takes | Clips | Cards | State |
|---|---|---|---|---|---|---|---|---|
| 112 | alpha-to-coverage | **none** | — | — | — | — | — | **nothing** |

Verified absent on the VM (the Mac mirrors the VM folder set). Its whole
existence is the sections.json entry plus the Dec 23, 2026 setup records.

**Chain context (reconcile when Ep112 stages):** Ep111 MSAA is staged with a
closing line that promises FXAA next ("The next cure gives up on samples
entirely — and just fixes the finished picture: F X A A") and a beat-2 exit
line leaning the same way; both were left verbatim in the Dec 29–30 AA trim
program on instruction, as an owner's-call item tied to this episode. Ep113
FXAA's Previous chain line notes Alpha-to-Coverage as not produced. When Ep112
is produced and staged: Ep111's Next and Ep113's Previous wire to it for real,
the "not produced" parenthetical comes out, and the owner decides whether
Ep111's spoken close is re-recorded or left as a survey-style pointer.

**Authoring:** from scratch, full pass — script (~450 words, standard length),
panels/visuals (the section's constructions are flat 2D; A2C's coverage-from-
alpha demo is a natural fit), opening sequence, takes, clips, cards (Anti-
Aliasing anchor 312.8°, position 4 → nominal hue 105.3° under scheme v2).

---

## 2. Color Spaces and Models atlas — Ep120–133 (anchor 259.9°)

All fourteen: **no folder, no draft — state: nothing.** The section exists only
as sections.json entries plus the entry template recorded in the section note:
(1) the problem the space/model solves; (2) its coordinates; (3) primaries,
white point and transfer function where relevant; (4) linear vs encoded form;
(5) where it is used; (6) conversion pitfalls.

| Ep | Slug | Title | State | Nearest existing material (context, not a draft) |
|---|---|---|---|---|
| 120 | cielab | What is CIELAB? | nothing | Ep3 (LMS/Pantone/LUV/XYZ) and Ep86 Delta E teach around it |
| 121 | cieluv | What is CIELUV? | nothing | Ep3 covers LUV in survey form |
| 122 | oklab | What is OKLab? | nothing | — |
| 123 | oklch | What is OKLCH? | nothing | — |
| 124 | munsell-color-system | What is the Munsell Color System? | nothing | — |
| 125 | natural-color-system | What is the Natural Color System? | nothing | — |
| 126 | ictcp | What is ICtCp? | nothing | Ep101 CICP (produced, parked) covers the H.273 family it lives in |
| 127 | ipt | What is IPT? | nothing | — |
| 128 | cam16 | What is CAM16? | nothing | — |
| 129 | adobe-rgb | What is Adobe RGB? | nothing | Ep14 gamut-coverage figures (Pointer's gamut, TFTCentral) |
| 130 | prophoto-rgb | What is ProPhoto RGB? | nothing | — |
| 131 | acescg | What is ACEScg? | nothing | The produced, DISPLACED `aces` episode folder (full production, 51 files incl. finals) is adjacent source material — the ACES working-space half of that episode is the natural claims/visual anchor. ACES itself stays displaced pending the owner's ruling; using its material for ACEScg does not settle that ruling. |
| 132 | scrgb | What is scRGB? | nothing | Ep21 HDR Color Data + Ep15–21 touch its family |
| 133 | ycocg | What is YCoCg? | nothing | Ep11–13 Y′CbCr family is the contrast case |

**Authoring:** all fourteen from scratch, one template pass each. These are
reference entries; the standard ~450-word length applies. Gamut/space diagrams
are computed constructions (flat 2D standard); chromaticity plots must follow
the standing rule — no gamut triangle drawn inside the spectral locus.

**Claims-audit note:** no drafts exist, so no audit is possible yet. At
drafting, each entry's factual spine is the template's six points; primaries /
white points / transfer functions must be anchored to primary sources (CIE
publications, Ottosson's OKLab/OKLCH notes, ITU-R BT.2124 for ICtCp, the ACES
documentation for ACEScg) before recording, per the standing fact discipline.

---

## 3. Blend Modes atlas — Ep134–158 (anchor 66.2°)

Entry template (in the section note and in each existing stub): (1) the
formula; (2) its neutral element; (3) darkens, lightens, or both; (4) separable
or non-separable; (5) where editors expose it; (6) behaviour in linear and HDR
data.

**Setup-only (5)** — stub folder with the template, nothing else:

| Ep | Slug | Title | Survey source material |
|---|---|---|---|
| 154 | multiply | What is Multiply? | Strong — the Dec 20, 2026 Ep26 survey draft (doc-review/ep26-blend-modes-script-draft-2026-12-20.md, 2,072 words) treats Multiply at length (17 mentions) |
| 155 | screen | What is Screen? | Strong — same draft (11 mentions). NOTE: the folder is `screen`, colliding in name with the Screens-section vocabulary, not with any folder |
| 156 | overlay | What is Overlay? | Light — same draft (6 mentions) |
| 157 | soft-light | What is Soft Light? | Light — same draft (5 mentions); Soft Light has multiple incompatible published formulas (Photoshop vs Pegtop vs SVG) — the draft's choice must be re-verified at drafting |
| 158 | hard-light | What is Hard Light? | Light — same draft (2 mentions) |

These five were formerly surveyed in Ep26; when Ep26 was refocused into the
purely additive Ep29 (produced, 803-word script), they were appended here
(Dec 23, 2026). The produced Ep29 script itself mentions Multiply/Screen only
in passing — the survey substance lives in the Dec 20 draft, not in any
produced episode.

**Nothing (20)** — no folder, no draft: Ep134 dissolve · 135 darken ·
136 color-burn · 137 linear-burn · 138 darker-color · 139 lighten ·
140 color-dodge · 141 lighter-color · 142 vivid-light · 143 linear-light ·
144 pin-light · 145 hard-mix · 146 difference · 147 exclusion · 148 subtract ·
149 divide · 150 hue · 151 saturation · 152 color · 153 luminosity. The Ep26
survey draft name-checks a few of these (hue, saturation, luminosity, divide,
darken, lighten, dissolve — 1–5 mentions each, survey depth only).

**Authoring:** all 25 from scratch against the template; the five setup-only
entries start from the survey draft's treatment. Demos are computed per-pixel
blend demonstrations over a photographic plate — the cinematic-plate standard
applies, with the formula drawn as a flat construction.

**Claims-audit note:** no per-episode drafts exist. The formulas are
spec-anchored (Adobe PDF Reference / Photoshop blend-mode documentation, W3C
Compositing and Blending Level 1 for the separable set and the four
non-separable component modes Hue/Saturation/Color/Luminosity). Known audit
traps to settle at drafting: Soft Light's formula variants; Pin Light / Vivid
Light edge behaviour at 0 and 1; Hard Mix's threshold definition; the
non-separable modes' Lum/Sat helper definitions (they are not per-channel).

---

## 4. Color in Software appendix — Ep159–171 (anchor 207.1°)

All thirteen: **setup-only** — a folder holding exactly one stub.md (the
Dec 25, 2026 setup record; no content, no template). What differs is what
stands behind the stub:

### 4a. The opening trio — nothing behind the stub (author from scratch)

| Ep | Slug | Title | State |
|---|---|---|---|
| 159 | working-color-space | What is a Working Color Space? | setup-only |
| 160 | scene-referred-color-space | What is a Scene-Referred Color Space? | setup-only |
| 161 | color-pipeline | What is a Color Pipeline? | setup-only |

Drafting note: the trio's concepts are already taught inside the produced tool
episodes (Blender's beat 1 is a working-space explainer; Unreal's beat 3 is a
working-space setting; every tool episode runs the identify → work → render
pipeline). Draft the trio FIRST and let the pairs point at them, or the section
will teach the same idea five times. Cross-check against Ep4 (What is a Color
Space?) and Ep160's neighbours to avoid re-teaching Ep4.

### 4b. The three split pairs — produced source episodes exist

Standing design (Dec 24, 2026 ruling): the produced `davinci-resolve-color`,
`blender-color`, `unreal-engine-color` episodes are the source material for
their SDR/HDR pairs. Each source folder is a complete production (script,
panels, 4/4 takes, 4/4 clips, cards, subtitles in 8 tracks, timings; Mac finals
canonical). Per pair, what exists to split vs what must be authored new:

**Ep162/163 — DaVinci Resolve SDR/HDR** (source: `davinci-resolve-color`,
794 narration words, 4 beats: The Grading Tool That Manages Itself · Three
Color Spaces: In, Timeline, Out · DaVinci Wide Gamut, DaVinci Intermediate ·
Or Speak Aces Instead)
- *Exists to split:* the managed-pipeline architecture (beats 1–2) serves both
  halves; beat 2 already contains the split's seed — grade once in the timeline
  space, then "change the output from a Rec. 709 television to an HDR master,
  and Resolve re-renders." Beat 3 (DWG/DI) is range-agnostic and can anchor
  either episode; beat 4's ACES output-transform material leans HDR.
- *Must be authored new:* an SDR episode needs its own opening/close and an
  SDR-delivery treatment (Rec. 709 output, gamma, broadcast deliverables) that
  the source only touches in passing — inherit ≈55%. An HDR episode is mostly
  new: HDR output transforms, PQ/HLG deliverables, HDR monitoring/scopes and
  metadata, Dolby Vision trimming are absent from the source — inherit ≈25%.
  Two episodes at ~450 words each = ~900 words against 794 inherited, so even
  the SDR half needs new connective material; nothing records as-is.
- *Stale lines to rewrite in any split:* beat 4's close ("Next, the same ideas
  in the tool that costs nothing at all") points at Blender — in appendix order
  the Resolve pair is still followed by the Blender pair, so the SDR episode's
  close must point to its own HDR sibling and only the HDR episode's close may
  point onward.

**Ep164/165 — Blender SDR/HDR** (source: `blender-color`, 778 words, 4 beats:
The Pipeline Hiding in the Free Tool · Textures In, Renders Out · Filmic:
Teaching the View Manners · AgX, and Borrowing a Studio's Config)
- *Exists to split:* beats 1–2 (OCIO config, working space, texture discipline,
  display declaration) are the SDR episode's spine; beats 3–4 (Filmic, AgX —
  view transforms rolling scene range onto a display) frame the HDR half, and
  AgX's "sixteen and a half stops" is the bridge.
- *Must be authored new:* the HDR episode's substance — Blender on HDR
  displays, HDR output paths, view transforms at HDR range — is not in the
  source, which treats SDR displays throughout: inherit ≈30% for HDR, ≈60%
  for SDR (beats 1–3 with a new close).
- *Stale lines to rewrite:* beat 1's "the library from three episodes ago"
  (OCIO was three episodes earlier in the OLD order; in the appendix OCIO is
  the finale, Ep172, AFTER Blender — the line is false in the new order in
  both halves); beat 2's "graded in the previous episode's tool" (Resolve —
  usable only loosely once the pairs intervene); beat 4's close ("Next, the
  same machinery at sixty frames per second") points at Unreal and can only
  survive on the HDR half.

**Ep166/167 — Unreal Engine SDR/HDR** (source: `unreal-engine-color`, 780
words, 4 beats: The Day Games Put On a Film Curve · The Render Is Not the
Picture · Choosing the Working Space · OpenColorIO, for When the Engine Joins
a Film)
- *Exists to split:* the most naturally splittable of the three — beat 1
  already separates the filmic default from its HDR routes ("routes prepared
  for HDR displays at a thousand and two thousand nits"); beat 2 states the
  SDR-monitor vs HDR-television presentation split outright; beat 3 (working
  space: linear sRGB vs ACEScg) divides SDR/HDR by production type; beat 4
  (OCIO plug-in, virtual production) leans HDR/film.
- *Must be authored new:* two openings/closes and the per-half delivery
  specifics; inherit ≈50% per half — the least new authoring of the three
  pairs.
- *Stale lines to rewrite:* beat 4's close ("The last episode of this section
  leaves the film world entirely, for the older color management that runs your
  desktop, your photographs and your printer") pointed at ICC Profiles, which
  is DISPLACED and not in the series; in appendix order the Unreal pair is
  followed by the Unity pair. The line cannot survive in either half.

### 4c. The two pairs with no source episode (author from scratch)

| Ep | Slug | Title | State |
|---|---|---|---|
| 168 | unity-sdr | What is SDR in Unity? | setup-only (stub only) |
| 169 | unity-hdr | What is HDR in Unity? | setup-only (stub only) |
| 170 | substance-painter-sdr | What is SDR in Substance Painter? | setup-only (stub only) |
| 171 | substance-painter-hdr | What is HDR in Substance Painter? | setup-only (stub only) |

The old Color in Software section never had Unity or Substance Painter
episodes — there is no produced source, no draft, no panels. All four are
full from-scratch productions (script, visuals, takes, clips, cards), written
against the pair pattern the three source pairs establish (same tool, SDR
workflow vs HDR workflow). Claims anchors at drafting: Unity's color-space
settings (Gamma/Linear project modes, HDR output) and Substance Painter's
color management (OCIO support, HDR painting/export) from the vendors' own
documentation.

### 4d. Ep172 OpenColorIO — produced, carried over (out of scope)

Full production exists (`opencolorio`, 798 words; canonical final 356.233 s —
over the 5:00 ceiling, produced before the gate). It carries over as-is per
the Dec 25, 2026 ruling. Two standing notes for whenever the appendix is
produced: its beat-4 close ("Aces is next.") is orphaned — ACES is displaced —
and sits on the rulings pile; and its duration would need an owner's
trim-vs-override call before it could stage under the current gate.

---

## 5. Claims-audit notes (all sections)

No unproduced episode has a draft, so no claims audit can be run in this pass —
audits attach at drafting, before recording, per section:

- **Ep112:** claims anchor to the GL/D3D multisample specifications (alpha-to-
  coverage semantics, coverage from alpha, its interaction with MSAA sample
  counts) and to Ep111's established coverage model, which it must not
  contradict.
- **Color Spaces atlas:** primary-source anchors per entry (CIE, ITU,
  Ottosson, AMPAS) — see §2.
- **Blend Modes atlas:** formula sources per §3; Soft Light variant choice and
  the non-separable helper definitions are the known traps.
- **Appendix pairs:** the three source episodes carry owner-approved drafts
  whose facts/hedges are anchored in each folder's `source.md` — splits inherit
  those anchors for inherited material; NEW material (Resolve HDR delivery,
  Blender HDR output, Unity, Substance Painter) needs its own primary-source
  pass at drafting.
- **Appendix trio:** duplication risk is the audit item — check claims and
  explanations against Ep4 and the tool episodes so the section teaches each
  idea once.

## 6. Proposed wave order (series order)

Production proceeds in series order, one wave per block, each episode through
the standing pipeline (draft → claims audit → owner's length gate at ~450
words verified before recording → panels/visuals → takes → timings → clips →
cards at production time → Mac build → package → stage unlisted):

1. **Wave 1 — Ep112 Alpha-to-Coverage.** Closes the last core gap; unblocks
  the Ep111/Ep113 chain reconciliation.
2. **Wave 2 — Color Spaces atlas, Ep120–133** (CIELAB → YCoCg, in order).
3. **Wave 3 — Blend Modes atlas, Ep134–158** (Dissolve → Hard Light, in
   order; the five former-survey modes land last, where the owner appended
   them).
4. **Wave 4 — Color in Software appendix, Ep159–171**: trio first
   (159–161), then the pairs in order — Resolve (162/163, split), Blender
   (164/165, split), Unreal (166/167, split), Unity (168/169, new),
   Substance Painter (170/171, new). Ep172 already produced.

Estimated authoring load: 35 episodes fully from scratch (Ep112, 14 atlas,
20 blend), 5 blend episodes from survey material, 6 appendix episodes by
splitting ~2,350 inherited words plus substantial new material (heaviest:
Resolve HDR, Blender HDR), 7 appendix episodes from scratch behind stubs
(trio + Unity + Substance pairs). Total new narration to write: roughly
53 episodes' worth at ~450 words — on the order of 22,000–24,000 words, of
which ~2,300 can be inherited/adapted from the three source episodes and
~1,500 from the Ep26 survey draft.

## 7. Explicitly out of scope / untouched by this plan

- **ACES (aces) and ICC Profiles (icc-profiles)** — produced, DISPLACED,
  awaiting the owner's ruling (drop vs a home). Not counted above; the `aces`
  folder is noted only as adjacent source material for Ep131 ACEScg.
- **Filtering Ep102–106** — produced, shelved by the owner's ruling; not part
  of this commission's census.
- **Camera trio Ep52–54** — unproduced but outside this task's scope.
- **Ep101 CICP** — produced, parked on the owner's deprioritization.
