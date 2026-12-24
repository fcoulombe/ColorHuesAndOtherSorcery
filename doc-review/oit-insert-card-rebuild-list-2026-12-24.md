# Intro-card rebuild list — Order-Independent Transparency insert (Dec 24, 2026)

Pass: "What is Order-Independent Transparency?" inserted at
Ep26 (owner ruling, Color chat, Dec 24, 2026, 13:37 EST; SETUP
ONLY). Every produced episode from old Ep26 onward moved +1, so
its intro card's number (landscape only) and golden-angle hue
are both stale wherever a card already exists.

## What this pass did

- `EP_LABEL` updated in 73 `build_umbrella.py` files
  ("Episode N" → "Episode N+1" — the label is the ONE place the
  number appears on the card).
- Intro cards regenerated on the VM with
  `build-tools/make_intro_cards.py` for all **83 produced
  episodes with old number ≥ 26** (both orientations; hue from
  the NEW position, hue(n) = ((n−1) × 137.508) mod 360; number
  on the landscape card only, portrait title-only; the 10
  EP_LABEL="" episodes — paint, rgbm, openexr, bc6h, h273-cicp,
  display-fundamentals, screens, projectors, light-perception,
  optics-lenses — carry no number, so only their hue changed).
- Frame verification (from the rendered cards): Additive
  Blending (Ep27) landscape reads "Episode 27 / What is
  Additive Blending?" and its portrait is title-only, as
  required; Linear vs Gamma Blending (Ep28) landscape reads
  "Episode 28 / What is Linear vs Gamma Blending?"; Bilateral
  Filter (Ep113) landscape reads "Episode 113 / What is a
  Bilateral Filter?" — numbers and titles exact, hues at the
  new positions.
- Order-Independent Transparency itself has NO cards — setup
  passes never generate them; they are made at production time.

The regenerated cards live in the VM episode folders. The Mac
sync set does not carry `intro-card.mp4` automatically (Dec 24,
2026 precedent: corrected cards were pushed to the Mac manually
and byte-verified) — **the new cards must reach the Mac before
any Mac rebuild below, or the rebuild bakes the old cards.**

## A. Built finals on the VM carrying a stale card — rebuild before publish/stage

Finals in `episodes/<slug>/out/` (mirrored in `files/out/`):

| Episode (new) | Slug | Stale card |
|---|---|---|
| 35 | paint | hue only |
| 50 | rgbm | hue only |
| 51 | openexr | hue only |
| 52 | bc6h | hue only |
| 58 | h273-cicp | hue only |
| 59 | display-fundamentals | hue only |
| 60 | screens | hue only |
| 68 | projectors | hue only |
| 72 | light-perception | hue only |
| 73 | reflection | number + hue |
| 74 | refraction | number + hue |
| 75 | diffraction | number + hue |
| 76 | interference | number + hue |
| 77 | polarization | number + hue |
| 81 | optics-lenses | hue only |
| 92 | exposure | number + hue |
| 93 | shutter-speed | number + hue |
| 94 | f-number | number + hue |
| 95 | iso | number + hue |
| 96 | contrast | number + hue |
| 97 | white-balance | number + hue |
| 34 | icc-profiles | number + hue |

(ICC Profiles' VM final is the Dec 24, 2026 review build; its
staging decision is still the owner's.)

## B. Staged YouTube uploads carrying a stale card — flagged for the publishing chat

- **Ep27 Additive Blending** — https://youtu.be/TpTrwKTiNTs
  (baked card reads "Episode 26"; description numbers/chains
  also stale — xref audit §3).
- **Ep28 Linear vs Gamma Blending** —
  https://youtu.be/bXv24zov0vg (baked card reads "Episode 27";
  description number stale — xref audit §3).
- The older parked staged cuts — RGBM (Ep50,
  https://youtu.be/vBZ7LjtRebE), BC6H (Ep52,
  https://youtu.be/nrawLfzXbLs), CICP (Ep58,
  https://youtu.be/Dk4OG-gGGK8) — carry EP_LABEL="" cards, so
  only their hue is stale; they were already parked for
  re-staging with the newest finals, which will now carry the
  new cards.

Both Alpha episodes need a Mac rebuild with the new cards plus
a replacement-upload pass; nothing was rebuilt or re-uploaded
in this pass.

## C. Mac-built finals recorded in the production records (finals on the Mac only)

Built Dec 23–24, 2026 per the Mac build logs; their finals
carry stale cards and need a rebuild with the new cards when
next built:

- Ep36 cmyk, Ep37 ink-vs-paint, Ep38 yellow-vs-green,
  Ep40 kubelka-munk (Paint four, build-log-3)
- Ep99 bilinear-filtering, Ep100 mipmapping, Ep101
  trilinear-filtering, Ep110 gaussian-blur (Dec 23 batch)
- Ep102 anisotropic-filtering (build-log-2/3)
- The Alpha six's Mac finals — Ep27/Ep28 are §B; Ep22–25 are
  upstream of the insert and unaffected.

## D. Prep-only episodes — no rebuild needed

The remaining produced episodes in the 83 (cards existed, no
final ever built — e.g. the Screens/Projectors deep-dives, the
Optics expansion, the codec blocks) take the new cards
automatically at their first build. Nothing to redo.

## Completion note

Regeneration batch completed Dec 24, 2026: all 83 produced
episodes with old number ≥ 26 regenerated (82 in the batch run
+ Additive Blending run first as the timing check), both
orientations, no failures and no missing titles. The three
frame checks above (Ep27, Ep28, Ep113) passed.
