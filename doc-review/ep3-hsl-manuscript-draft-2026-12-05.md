# Ep3 — manuscript insert for the HSL mention (DRAFT — not applied)

Prepared Dec 5, 2026, from the owner's note of the same day ("ep3 should say
hsv and hsl"). Target: Google Doc "Color Science for Computer Graphics",
**Color Fundamental** tab, Episode 3 section, under the `## HSV / HSL`
heading. **The Google Doc has NOT been edited** — this draft is for the
owner's approval first. Wording is drawn from the episode's own narration
(beats 4–5), condensed to manuscript prose.

## Current state of the section (audit, Dec 5, 2026)

- The heading already names both: `## HSV / HSL`.
- The body under it is a single pasted sentence — "Hue Saturation
  Lightness/Value are 2 color models that rearrange the geometry of RGB in
  an attempt to be more intuitive and perceptually relevant than the
  cartesian (cube) representation." — which never separates the two models:
  nothing on HSL's lightness vs HSV's value, nothing on the double cone.
  The episode itself carries exactly that material; the manuscript does not.

## Proposed insert

Insert the following paragraph immediately after that opening sentence,
still under `## HSV / HSL` (before `## What is a Hue?`):

> The two models split on the third coordinate. HSV calls it value: how bright the color is, from black up to the full, pure hue. HSL calls it lightness instead — not the light itself, but your perception of that luminance, judged against a similarly lit object nearby, which is why HSL often feels closer to perception. The geometry splits with it. HSV is drawn as a cone, or a cylinder: hue around the outside, saturation from the grey centre outward, value running from the black point up to the bright rim. HSL stretches that shape into a double cone, so black and white both come to points and the purest colors sit around the middle. Neither model invents new colors — almost every color picker is one of these two shapes in disguise.

(Episode wording it draws on: Beat 4 — "H S V calls it value: how bright the
color is, from black up to the full, pure hue. H S L calls it lightness
instead. Lightness is not the light itself. Luminance is the physical
measurement. Lightness is your perception of that luminance, judged against
a similarly lit object nearby… That is why H S L often feels closer to
perception." Beat 5 — "H S V is often drawn as a cone, or a cylinder… H S L
stretches that shape so white and black both come to points, with the purest
colors around the middle. You have met both already: almost every color
picker on your phone or computer is one of these shapes in disguise.")

## Notes

- No heading change needed — `## HSV / HSL` already names both models.
- The [OLD] Color Fundamental tab has a bare `## HSV / HSL` outline heading
  — that tab is never edited; nothing proposed there.
