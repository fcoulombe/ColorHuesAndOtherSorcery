# Intro-card rebuild list — Screen-Door Transparency insert + Linear vs Gamma Blending reposition (Dec 24, 2026)

Pass: "What is Screen-Door Transparency?" inserted at Ep28 and
Linear vs Gamma Blending repositioned to Ep25 (owner rulings,
Color chat, Dec 24, 2026, 23:42 + 23:44 EST; SETUP ONLY). Final
Alpha Compositing order: 22 Alpha · 23 Painter's Algorithm ·
24 Porter-Duff · **25 Linear vs Gamma Blending** · **26
Premultiplied Alpha** · **27 Order-Independent Transparency** ·
**28 Screen-Door Transparency** · **29 Additive Blending**.
Every produced episode from old Ep29 onward moved +1, and the
four produced Alpha episodes from Premultiplied onward changed
number inside the section, so intro cards (number on landscape
only + golden-angle hue) are stale wherever a card exists at an
old position.

## What this pass did

- `EP_LABEL` updated in 75 `build_umbrella.py` files. The four
  Alpha moves: linear-vs-gamma-blending "Episode 28" → "Episode
  25", premultiplied-alpha "Episode 25" → "Episode 26",
  order-independent-transparency "Episode 26" → "Episode 27",
  additive-blend-modes "Episode 27" → "Episode 29". The other 71
  are the +1 tail (old Ep29 and up).
- Intro cards regenerated on the VM with
  `build-tools/make_intro_cards.py` for all **85 produced
  episodes whose position changed** (both orientations; hue from
  the NEW position, hue(n) = ((n−1) × 137.508) mod 360; number
  on the landscape card only, portrait title-only; the 10
  EP_LABEL="" episodes — paint, rgbm, openexr, bc6h, h273-cicp,
  display-fundamentals, screens, projectors, light-perception,
  optics-lenses — carry no number, so only their hue changed).
- Screen-Door Transparency itself has NO cards — setup passes
  never generate them; they are made at production time.

The regenerated cards live in the VM episode folders. The Mac
sync set does not carry `intro-card.mp4` automatically —
**the new cards must reach the Mac before any Mac rebuild
below, or the rebuild bakes the old cards.**

## A. Built finals on the VM carrying a stale card — rebuild before publish/stage

Finals in `episodes/<slug>/out/` (mirrored in `files/out/`):

| Episode (new) | Slug | Stale card |
|---|---|---|
| 36 | paint | hue only |
| 51 | rgbm | hue only |
| 52 | openexr | hue only |
| 53 | bc6h | hue only |
| 59 | h273-cicp | hue only |
| 60 | display-fundamentals | hue only |
| 61 | screens | hue only |
| 69 | projectors | hue only |
| 73 | light-perception | hue only |
| 74 | reflection | number + hue |
| 75 | refraction | number + hue |
| 76 | diffraction | number + hue |
| 77 | interference | number + hue |
| 78 | polarization | number + hue |
| 82 | optics-lenses | hue only |
| 93 | exposure | number + hue |
| 94 | shutter-speed | number + hue |
| 95 | f-number | number + hue |
| 96 | iso | number + hue |
| 97 | contrast | number + hue |
| 98 | white-balance | number + hue |
| 35 | icc-profiles | number + hue |
| 27 | order-independent-transparency | card reads "Episode 26" |
| 29 | additive-blend-modes | card reads "Episode 27" — rebuilt TODAY for the OIT renumber, stale AGAIN |
| 25 | linear-vs-gamma-blending | card reads "Episode 28" — rebuilt TODAY for the OIT renumber, stale AGAIN |

(ICC Profiles' VM final is the Dec 24, 2026 review build; its
staging decision is still the owner's.)

## B. Staged YouTube uploads carrying a stale card — flagged for the publishing chat, deliberately NOT re-done tonight

The owner re-reviews Alpha on Dec 25, 2026; any restaging rides
with his review verdicts. Nothing was rebuilt or re-uploaded in
this pass.

- **Ep25 Linear vs Gamma Blending** — https://youtu.be/B2xic6Rasas
  (baked card reads "Episode 28"; description self/chain numbers
  also stale — xref audit §5).
- **Ep26 Premultiplied Alpha** — https://youtu.be/HMTu1a-2Cdo
  (baked card reads "Episode 25"; description self number stale).
- **Ep27 Order-Independent Transparency** —
  https://youtu.be/dLnVpP8juC8 (baked card reads "Episode 26";
  its description Next names "Episode 27 — Additive Blending" —
  Additive is now Ep29 and the Next line must point to
  Screen-Door Ep28 when that episode is produced and staged).
- **Ep29 Additive Blending** — https://youtu.be/glX6x5gFUmE
  (baked card reads "Episode 27"; description self/Previous/Next
  stale — xref audit §5).
- The older parked staged cuts — RGBM (Ep51,
  https://youtu.be/vBZ7LjtRebE), BC6H (Ep53,
  https://youtu.be/nrawLfzXbLs), CICP (Ep59,
  https://youtu.be/Dk4OG-gGGK8) — carry EP_LABEL="" cards, so
  only their hue is stale; they were already parked for
  re-staging with the newest finals, which will now carry the
  new cards.

## C. Mac-built finals recorded in the production records (finals on the Mac only)

Built Dec 23–24, 2026 per the Mac build logs; their finals
carry stale cards and need a rebuild with the new cards when
next built:

- Ep37 cmyk, Ep38 ink-vs-paint, Ep39 yellow-vs-green,
  Ep41 kubelka-munk (Paint four, build-log-3)
- Ep100 bilinear-filtering, Ep101 mipmapping, Ep102
  trilinear-filtering, Ep111 gaussian-blur (Dec 23 batch)
- Ep103 anisotropic-filtering (build-log-2/3)
- The Alpha trim-batch Mac finals (build-log-4): Ep26
  premultiplied-alpha (card reads "Episode 25") — Ep23
  painters-algorithm and Ep24 porter-duff are upstream of the
  changes and unaffected; Ep25 linear-vs-gamma-blending's Mac
  final is the §B staged upload's source.

## D. Prep-only episodes — no rebuild needed

The remaining produced episodes in the 85 (cards existed, no
final ever built — e.g. the Screens/Projectors deep-dives, the
Optics expansion, the codec blocks) take the new cards
automatically at their first build. Nothing to redo.

## Completion note

Regeneration batch completed Dec 24, 2026: all 85 produced
episodes whose position changed regenerated, both orientations,
no failures and no missing titles (verified by file audit after
the batch: 85/85 slugs carry both cards at the new positions).
Frame verification from the rendered landscape cards: Linear vs
Gamma Blending reads "Episode 25 / What is Linear vs Gamma
Blending?", Premultiplied Alpha "Episode 26 / What is
Premultiplied Alpha?", Order-Independent Transparency "Episode
27 / What is Order-Independent Transparency?", Additive Blending
"Episode 29 / What is Additive Blending?", Bilateral Filter
"Episode 114 / What is a Bilateral Filter?" — numbers and titles
exact, hues at the new positions.
