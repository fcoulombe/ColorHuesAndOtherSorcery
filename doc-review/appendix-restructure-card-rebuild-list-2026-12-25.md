# Card rebuild list — Appendix restructure (Dec 25, 2026)

Pass: the Dec 25, 2026 appendix restructure (161 episodes; Light
and Perception, Optics and Lenses, Cameras, Screens and
Projectors move up behind Alpha Compositing; Color in Software
becomes the Ep148–161 appendix; ACES and ICC Profiles displaced).

**Done in this pass (VM):** EP_LABEL updated in `build_umbrella.py`
and intro cards regenerated via `build-tools/make_intro_cards.py`
for all 76 card-bearing episodes whose number changed — every
produced episode from old Ep30 onward. Golden-angle hues derive
from the NEW positions (hue = ((N−1) × 137.508) mod 360). The 10
hue-only episodes (EP_LABEL = "" — light-perception,
optics-lenses, display-fundamentals, screens, projectors, paint,
rgbm, openexr, bc6h, h273-cicp) carry no number anywhere; only
their hues changed. Alpha Compositing (Ep22–29) did not move: no
Alpha cards were touched, and **the staged Alpha set is
UNAFFECTED by this pass**.

**Standing warning:** the regenerated VM cards do NOT reach the
Mac through the 10-minute sync (its flush set does not carry
`intro-card.mp4`). Any Mac rebuild of a renumbered episode before
its new card is pushed to the Mac will bake the STALE card. Push
the new cards (byte-verified) before any Mac rebuild below.

## Built finals carrying stale cards — rebuild before any publish

### VM finals in `episodes/<slug>/out/` (21 episodes)

Number + hue stale (EP_LABEL carries the number):

| Episode | New | Final on disk still reads |
|---|---|---|
| Reflection (`reflection`) | 31 | Episode 74-era card |
| Refraction (`refraction`) | 32 | old number/hue |
| Diffraction (`diffraction`) | 33 | old number/hue |
| Interference (`interference`) | 34 | old number/hue |
| Polarization (`polarization`) | 35 | old number/hue |
| Exposure (`exposure`) | 50 | Episode 93-era card |
| Shutter Speed (`shutter-speed`) | 51 | old number/hue |
| F-Number (`f-number`) | 52 | old number/hue |
| ISO (`iso`) | 53 | old number/hue |
| Contrast (`contrast`) | 54 | old number/hue |
| White Balance (`white-balance`) | 55 | old number/hue |

Hue-only stale (no number on the card by design):

| Episode | New |
|---|---|
| Light and Perception (`light-perception`) | 30 |
| Optics and Lenses (`optics-lenses`) | 39 |
| Display Fundamentals (`display-fundamentals`) | 56 |
| Screens Technology (`screens`) | 57 |
| Projectors Technology (`projectors`) | 65 |
| How does paint work? (`paint`) | 69 |
| RGBM (`rgbm`) | 84 |
| OpenEXR (`openexr`) | 85 |
| BC6H (`bc6h`) | 86 |
| H.273 / CICP (`h273-cicp`) | 92 |

### Mac-only finals (built on the owner's Mac; no VM final)

From the verified Mac build logs — these finals exist only on the
Mac and carry their build-date cards:

- Paint four: CMYK (now Ep70), Ink vs Paint (Ep71), Yellow vs
  Green (Ep72), Kubelka-Munk (Ep74) — Mac build-log-3, Dec 24,
  2026, at their screen-door numbers.
- Filtering four: Bilinear Filtering (now Ep94), Mipmapping
  (Ep95), Trilinear Filtering (Ep96), Anisotropic Filtering
  (Ep97) — Mac builds Dec 23, 2026.
- Gaussian Blur (now Ep105) — Mac build Dec 23, 2026.

Each needs its regenerated VM card pushed to the Mac, then a Mac
rebuild, before it can publish.

### Special cases

- **OpenColorIO (now Ep161):** card regenerated at the new number
  and finale hue. Its `out/` held no landscape-with-intro-outro
  final at inventory, so no built final carries a stale card; the
  next build (VM or Mac, with the new card present) is correct by
  construction.
- **ICC Profiles (DISPLACED):** the Dec 24, 2026 VM review build
  carries an Ep35 card. Moot while the episode is displaced —
  AWAITING OWNER RULING; no rebuild.
- **ACES (DISPLACED):** no card/final implications recorded in
  this pass; folders untouched.
- **Staged RGBM / BC6H / CICP uploads** (`vBZ7LjtRebE`,
  `nrawLfzXbLs`, `Dk4OG-gGGK8`): their baked cards and description
  numbers are stale AGAIN under this pass (now Ep84 / Ep86 /
  Ep92). Parked with the pending re-stage — no action.
- **Alpha staged set:** numbers unchanged (Ep22–29); the card
  staleness recorded in
  `doc-review/screen-door-insert-card-rebuild-list-2026-12-24.md`
  stands as-is and rides with the owner's Dec 25, 2026 review.
