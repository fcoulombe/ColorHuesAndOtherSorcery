# Golden-angle hue demo — per-episode intro-card colours (Nov 28, 2026)

DEMO ONLY, awaiting owner verdict. Production cards and the production
EPISODE_HUES table in build-tools/make_intro_cards.py are UNCHANGED
(still the even-wheel strawman values in the table; production cards
still all series orange — verified below).

## Assignment

hue(n) = ((n − 1) × 137.508) mod 360, Ep1 = 0.0° (series orange stays
the home base). Values computed in code from the formula
(render_golden_demo.py, this folder), rounded to 0.1°.

| Ep | Slug | Rotation | Measured accent hue* |
|----|------|---------:|---------------------:|
| 1 | ep1-intro | 0.0° | 28.8° (orange) |
| 2 | ep2-whats-a-color-model | 137.5° | 165.9° (teal) |
| 3 | ep3-hsv | 275.0° | 301.5° (magenta-purple) |
| 4 | ep4-lms-pantone-xyz | 52.5° | 84.2° (yellow-green) |
| 5 | ep5-color-space | 190.0° | 218.1° (blue) |
| 6 | ep6-dynamic-range | 327.5° | 355.8° (red) |
| 7 | ep20-light-perception | 105.0° | 133.6° (green) |
| 8 | ep9-bt-standards | 242.6° | 269.6° (violet) |
| 9 | ep21-optics-lenses | 20.1° | 45.8° (amber) |
| 10 | ep22-display-fundamentals | 157.6° | 189.2° (cyan) |
| 11 | ep23-projectors | 295.1° | 322.8° (magenta-pink) |
| 12 | ep24-screens | 72.6° | 101.5° (lime) |
| 13 | ep7-sdr | 210.1° | 237.8° (blue-violet) |
| 14 | ep10-ycbcr | 347.6° | 18.2° (red-orange) |
| 15 | ep12-dci-p3 | 125.1° | 152.7° (green-teal) |
| 16 | ep13-hdr | 262.6° | 288.6° (purple) |
| 17 | ep25-paint | 40.1° | 70.6° (yellow) |

\* Measured dominant hue of strongly saturated pixels in the settled
frame — i.e. where the series orange (28.8°) actually lands after the
rotation. This is the colour a viewer sees, as opposed to the rotation
amount.

## How it was rendered

render_golden_demo.py imports build-tools/make_intro_cards.py and
calls make_card(ep_dir, "portrait", label, title, hue=<golden value>,
out_path=<this folder>/cards/...) per episode — the exact production
rendering path (same sting, same title-first overlay, ffmpeg hue=h=
applied to the composed card), with explicit hue arguments. The
EPISODE_HUES table was never read for values and never modified.
Settled frames were extracted at 6.5 s, the same moment as the
even-wheel demo. Strips were composed with PIL in the same layout as
hue-strip-17episodes.png (3 cols × 6 rows, 360×640 frames, labelled
bands); compare-even-vs-golden-ep1-6.png pairs each even-wheel frame
(left) with its golden counterpart (right) for Episodes 1–6.

## Production integrity (checked after rendering)

- md5 of all 34 production cards (episodes/*/intro-card*.mp4):
  unchanged, byte for byte.
- Dominant saturated hue of every production portrait card:
  28.8–28.9° (series orange), max deviation from 29° is 0.2°.
- make_intro_cards.py untouched (same size/mtime as before the demo).

## Honest read on distinctness

Golden-angle fixes the even wheel's real problem and it isn't close:
under the even wheel, adjacent episodes differ by 21.2° and Ep2 is
barely distinguishable from Ep1; under golden-angle, consecutive
episodes are ALWAYS 137.5° apart in rotation, so any two episodes a
viewer sees back-to-back (or side by side in a playlist grid next to
their neighbours) are unmistakably different colours — Ep2 lands on a
vivid teal (165.9°) against Ep1's orange, Ep3 on magenta-purple, Ep4
on yellow-green. As a sequence, it reads as 17 distinct identities.
The honest caveat is in absolute wheel terms: golden-angle's minimum
gap between ANY two episodes (~20° of rotation) is about the same as
the even wheel's uniform spacing, and a few non-adjacent pairs land in
the same family neighbourhood — tightest is Ep14 (red-orange, measured
18.2°) vs Ep1 (orange, 28.8°), ~11° apart in measured hue, then Ep1 vs
Ep9 (amber, 45.8°); there is also a green-teal cluster (Ep7 133.6°,
Ep15 152.7°, Ep2 165.9°, Ep10 189.2°) and a purple-magenta cluster
(Ep8 269.6°, Ep16 288.6°, Ep3 301.5°, Ep11 322.8°) whose members are
individually distinct shades but share a family. None of those pairs
are neighbours in the series, so in practice the collisions cost
little; but if the owner wants every episode unique even in isolation,
one or two hand nudges (Ep14 is the candidate) would finish the job.
