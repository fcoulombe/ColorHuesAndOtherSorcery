# Section-Based Hue Scheme — Proposal

Dec 27, 2026 · Owner commission: "Design a section-based hue scheme for the whole series" (tapped after the card hue map confirmed six orange section openers). **DESIGN ONLY — no cards, builds or uploads were changed.**

Evidence base: `card-hue-map-2026-12-27.md` (79 finals measured). Preview strip: `files/hidden_files/section-hue-scheme-2026-12-27/hue-strip-proposed.png` — same visual language as the current-state strip, all 168 slots.

## The scheme in one paragraph

Hue stops being a function of the global episode number and becomes a function of **(section, position within section)**. Each of the 19 sections owns an **anchor hue**; the section's opener sits exactly on the anchor, and episodes fan forward from it in **+5° steps inside a 60° window**, folding back triangularly when a long section would leave the window. Anchors are spread so consecutive sections in series order sit **141–166° apart** (near-complementary — maximum contrast across the seams viewers binge through), and exactly **one** opener in the whole series sits in the orange band: Color Fundamentals, deliberately, keeping continuity with the published Ep1.

## Offset convention — read this first

All hues in this proposal are stated as **measured** hues (what the viewer sees on the rendered card). The card artwork adds a consistent ≈ **+27°** offset over the generator's nominal value (median measured across Ep1–41 in the hue map). The generator table therefore stores **nominal = measured − 27°**; both columns are given in the anchor table so there is no ambiguity at implementation time. The +27° offset itself is unchanged — it is a property of the artwork, not of the keying.

## Anchor table (all 19 sections, series order)

| # | Section | Opener | Nominal (generator) | Measured (on card) | Color |
|---|---|---|---|---|---|
| 1 | Color Fundamentals | Ep1 | 8.0° | **35.0°** | orange — the series' one designated orange |
| 2 | SDR | Ep7 | 154.3° | **181.3°** | teal / cyan |
| 3 | HDR | Ep15 | 295.2° | **322.2°** | magenta |
| 4 | Alpha Compositing | Ep22 | 101.4° | **128.4°** | green |
| 5 | Light and Perception | Ep30 | 242.3° | **269.3°** | violet |
| 6 | Optics and Lenses | Ep42 | 48.6° | **75.6°** | yellow-green (lime) |
| 7 | Cameras | Ep52 | 189.5° | **216.5°** | blue |
| 8 | Screens | Ep61 | 330.4° | **357.4°** | rose-red |
| 9 | Projectors | Ep70 | 136.7° | **163.7°** | teal-green |
| 10 | Paint | Ep74 | 277.6° | **304.6°** | purple |
| 11 | Measurement | Ep80 | 83.8° | **110.8°** | green |
| 12 | Image Codecs | Ep85 | 224.7° | **251.7°** | violet-blue |
| 13 | Video Codecs | Ep92 | 31.0° | **58.0°** | yellow |
| 14 | Filtering | Ep98 | 171.9° | **198.9°** | azure |
| 15 | Anti-Aliasing | Ep105 | 312.8° | **339.8°** | magenta |
| 16 | Convolution | Ep111 | 119.1° | **146.1°** | teal-green |
| 17 | Color Spaces and Models | Ep116 | 259.9° | **286.9°** | violet |
| 18 | Blend Modes | Ep130 | 66.2° | **93.2°** | yellow-green |
| 19 | Color in Software | Ep155 | 207.1° | **234.1°** | blue |

**How the anchors were derived** (a method, not hand-tuning): one anchor is placed at 35.0° measured (Fundamentals — see below); the remaining 18 tile the rest of the wheel evenly (58.0° + k × 17.61°). The 19 sorted anchor positions are then dealt to the sections in series order by a **stride-8 permutation** (position index `(8 × (k−1)) mod 19`; 8 is coprime with 19, so every section gets a distinct anchor, and consecutive sections jump 8 anchor-slots ≈ 141–166° around the wheel). The recorded artifact is the table above, keyed by **section slug** — if sections are ever reordered again, each anchor travels with its section and no hue changes.

**Why Fundamentals keeps orange:** Ep1 is the most-seen card in the series and is already orange (measured 28.8°). The complaint was never that orange exists — it's that *six* sections opened with it. The scheme keeps exactly one orange opener, at the front door, 35.0° vs today's 28.8° (a 6° nudge, the smallest change of any published opener).

## The within-section rule

```
measured_hue(section s, position i)  =  ( anchor[s] + fold((i − 1) × 5°) ) mod 360
fold(x):  r = x mod 120;  return r if r ≤ 60 else 120 − r        (triangular fold into [0°, 60°])
generator nominal = measured − 27°
```

- **Opener = anchor, exactly** (i = 1 → offset 0). Section identity is carried by the opener; every opener in the series is one of the 19 audited anchors.
- **Step +5° per episode.** Justification: at the card artwork's saturation and value, a 5° hue step is roughly twice the just-noticeable difference for large saturated fields — consecutive thumbnails in a playlist grid are unmistakably different colors, yet 12 episodes in (Light, the longest core section) the section has drifted only 55°, still inside one named color family. The old golden-angle walk jumped 137.5° *within* sections, which is why episodes of one section looked unrelated.
- **Window 60°, triangular fold.** No episode ever sits more than 60° from its section's anchor, so a section always reads as one family (anchor color ± one neighboring family at the far end). The fold — rather than a clamp or a wrap — keeps every consecutive pair exactly 5° apart even in the longest sections: Blend Modes (25 episodes) walks 0, 5, …, 60, 55, …, 5, 0 and Color Spaces (14) walks 0, …, 60, 55, 50 — neighbor contrast never collapses, at the price of re-using hues inside the atlas after 13 episodes (13 distinct hues per section). For reference atlases consumed one entry at a time, that is the right trade.
- **Append-stable for the open-ended atlases.** The offset depends only on the episode's *position within its section*, never on the section's length or on the global episode number. Appending a Blend Modes or Color Spaces entry at the end changes no existing episode's hue — the failure mode that produced today's eight stale generations (every global renumber silently re-keyed everything downstream) is structurally impossible under this scheme. A future insert *inside* a section re-keys only that section's tail from the insert point.
- **One place of record.** Implementation is: the anchor table above added to `files/build-tools/sections.json` (one hue value per section), and `hue_for()` in the card generator changed from `(episode_number)` to `(section_slug, position_in_section)`. No per-episode values exist anywhere.

## Collision audit of the design itself

First, an honest constraint: the commission asked for no two openers within 40° of each other. With **19 openers on a 360° wheel that is mathematically impossible** — even a perfectly even spread gives 360/19 ≈ 18.9° between neighbors. (The current scheme's worst pairs sit 6.1° apart.) The design therefore optimizes what is actually achievable and perceptually binding:

| Check | Current (measured) | Proposed |
|---|---|---|
| Openers in the orange band (15–55°) | **6 of 12** first cards (Ep1, 22, 30, 42, 55, 70) | **1 of 19** (Fundamentals, by design) |
| Closest opener pair | 6.1° (Ep1 ↔ Ep22) | **17.6°** (theoretical max 18.9°) |
| Consecutive-section opener distance | as low as 19.1° (Alpha → Light) | **140.9–166.3°** (every seam) |
| Worst binge seam (last ep of a section → next opener) | not defined under global walk | **≥ 95.9°** (Optics → Cameras) |
| Distinct offset generations in the fleet | 8 | 1 (by construction) |
| Cross-section exact hue duplicates (e.g. Ep57 = Ep61 = 303.5°) | present | openers: none within 17.6°; non-opener episodes of *different* sections can still share a hue where two 60° fans overlap — accepted, since identity is carried by openers and titles, and fans of anchor-neighboring sections belong to sections far apart in series order |

- **Orange band:** exactly one opener (Fundamentals, 35.0°). The nearest other openers are Video Codecs at 58.0° (yellow, 3° clear of the band edge) and Screens at 357.4° (rose-red). The forward warning from the hue map — Ep85 Image Codecs and Ep111 Convolution would have opened orange under the old formula — is resolved: they anchor at 251.7° (violet-blue) and 146.1° (teal-green).
- **Muddy zones:** the card artwork renders every hue at the same fixed saturation/value, so muddiness (a low-saturation failure) cannot arise from hue choice alone. The two yellow-green anchors (Optics 75.6°, Blend Modes 93.2°) render as vivid lime/chartreuse at card saturation, not olive; the one genuinely low-chroma-looking region of the wheel, the 45–70° amber-browns at low value, holds no anchor except the designated orange at full card saturation.
- **Fan overlap:** each section's fan extends only in the + direction from its anchor. Two sections whose anchors are 17.6° apart (the closest pairs: Alpha ↔ Convolution, HDR ↔ Anti-Aliasing, Light ↔ Image Codecs, Paint ↔ Color Spaces, Screens ↔ Anti-Aliasing) have overlapping fan ranges — but in every case the pair is separated by at least five sections in series order, so their episodes never sit adjacent in a playlist or a binge sequence.

## Implementation cost

A hue change is mechanically cheap per episode — regenerate the intro+outro card pair and re-join, exactly like the Dec 27 card-match fixes: no beat re-renders, durations and subtitle streams unchanged. The cost is in the *re-delivery*, grouped:

| Group | Episodes with finals | Change hue | Cost per episode |
|---|---|---|---|
| **Published Ep1–41** (YouTube public) | 41 | **40** | Republish: replacement upload, playlist/chain re-pointing, old upload deleted (the Alpha Ep25/26 republish is the worked precedent). Ep19 Dolby Vision lands within 3° of its current card — no visible change, exempt. |
| **Staged, unlisted** — Optics Ep42–51 (10), Cameras Ep55–60 (6), Filtering Ep103–104 (2) | 18 | **18** | Re-stage: replacement unlisted upload in the same playlist position (the text-fix/card-match batches are the worked precedent). |
| **Produced, never staged** — Screens Ep61–62, Projectors Ep70, Paint Ep74–77 + 79, Image Codecs Ep89–91, CICP Ep97, Filtering Ep98–102, Convolution Ep112 + 114, OCIO Ep168 | 20 | **20** | Rebuild only: card pair regenerated and re-joined on the Mac; no upload exists to replace. |
| **Not yet produced** | 89 | — | Zero rework: the scheme applies at first production. |
| **Total** | **79 finals** | **78 change hue** | |

Notes on sequencing if adopted: the staged and produced-unstaged groups (38 episodes) can be re-keyed any time without touching anything public. The published 40 are the owner's call as a batch — the same "no views yet, republish is cheap" logic he applied to Alpha Ep25/26 extends naturally, but Light was published today and Optics/Cameras are mid-review, so there is no urgency coupling: the scheme can be adopted for everything unpublished now and the published fleet re-keyed in one later pass. What should *not* happen is another partial adoption — a half-re-keyed fleet is exactly how the eight-generation mess formed.

## What this proposal does not do

No cards were regenerated, no builds run, no uploads touched. `sections.json` and the card generator are unchanged. Adoption is a separate commission: (1) record the anchor table in sections.json, (2) change `hue_for()` to the (section, position) function, (3) re-key in the cost order above.
