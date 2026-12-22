# Episode 62 — What is Additive and Blend Modes? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the fifth episode of the Alpha Compositing section
(Episodes 58–63), commissioned the same day.

Placement: Episode 62, fifth in the Alpha Compositing
section. It generalises Episode 60's operator family — plus
first, as promised in Episode 60's beat 4 and Episode 61's
closing beat — and its final beat plants the assumption
Episode 63 dismantles: every blend-mode formula on the shelf
runs on encoded values.

Continuity: builds on Episode 60 (plus is Porter-Duff's;
blend modes are the operator family generalised, per the
Dec 20, 2026 mapping) and Episode 61 (the emission pixel —
color with no occlusion — is the stored form of an additive
sprite). The light-adds premise is Episode 2's (the color
model episode: additive models start from black and add
light), a legitimate backward reference in the final order. The
bloom reference is to the H D R block (Episodes 15–21),
whose finishing-chain passages name bloom, likewise
backward. The multiply-as-absorber reading in beat 2 points
physically toward the Paint section's layer multiplication
— but Paint sits after this section in the final order, so
the narration makes the physical point without naming paint
or pigments as a covered topic; the full contrast is
recorded in the Draft facts only. No hue-family modes
(hue, saturation, color, luminosity) are taught; the
episode covers the arithmetic families and says so by
omission.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice
("H D R", "W three C" for the consortium's initials, per the
series' letter-acronym practice). Numbers are written the
way the narrator says them ("zero to one" for the 0.0–1.0
range). Narration as drafted: 794 words, ≈5:21 at the
series' measured pace. Beat headers below are planning
aids for this draft only — they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Blend modes" (fetched Dec 20, 2026) —
Normal, Multiply, Screen, Overlay, Hard Light, Soft Light,
and Linear Dodge as additive blending — with "Alpha
compositing" for plus as a Porter-Duff operator, exactly as
the Dec 20, 2026 Wikipedia mapping prescribes (the article's
formulas are defined on encoded 0.0–1.0 values, which is the
bridge into Episode 63).

## Beat 1 — Plus: The Operator That Adds Light (clip: beat1.mp4)
"Porter-Duff's family had one member that never divided anything: plus. Plus adds the two pixels together — color to color — and the result is brighter than either. It sounds like a bookkeeping trick until you remember what the numbers are. In a linear pipeline a pixel's value is light, and light — as this series established back in the color model episode — simply adds. Two lamps aimed at one wall do not take turns; the wall receives both. Plus is the compositing operator that tells the truth about light, and in image editors it survives under a plainer name: linear dodge, which is just the two layers summed. Its character follows from the arithmetic. Adding black changes nothing — black is no light at all. Adding anything bright enough clips to white and stays there, because in an eight-bit file the sum has nowhere else to go. But run plus in the half-float buffers from the H D R episodes and the sums have headroom: they pile past one, intact, and wait for tone mapping to decide what white finally means. That is why additive blending is the native language of glow: fire, sparks, lightning, and the bloom the H D R episodes kept naming are all plus, applied over and over."

## Beat 2 — Multiply and Screen: The Layer Pair (clip: beat2.mp4)
"Open a photo editor and the blend modes below Normal are a small arithmetic zoo. Two of them are the load-bearing pair. Multiply does what it says: the two layers' values, each between zero and one, are multiplied together. Products of fractions shrink, so multiply can only darken. White is its neutral element — multiply by white and the other layer survives untouched — and black is its floor: multiply by black and the result is black. Screen is multiply seen in a mirror: invert both layers, multiply, invert back. Where multiply darkens, screen lightens; black is its neutral element, and white is its ceiling. Both modes are commutative — swap the two layers and the result is identical, a freedom the over operator never offered. And the pair reads like the two ways things stack in the physical world. Multiply is the arithmetic of absorbers laid over one another: each layer passes a fraction of the light and keeps the rest, the way stacked filters behave. Screen is the arithmetic of lights combined — each layer contributing what the other lacks. One pair of formulas: one for taking light away, one for putting it back."

## Beat 3 — The Contrast Family (clip: beat3.mp4)
"Between multiply and screen sits the family editors actually reach for. Overlay asks the base layer which side of middle gray it is on. Where the base is dark, it multiplies; where the base is light, it screens. Darks get darker, lights get lighter, and middle gray itself is left alone. Blend an image with itself in overlay and its contrast steepens into an S-curve — the mode's whole career in a single gesture. Hard light runs the same combination with the layers' roles exchanged: the test is applied to the top layer instead of the base, and the result hits harder. Soft light is the same idea at low volume, a gentle contrast nudge — and a curiosity. It has no single agreed formula. Different programs compute it differently: the versions agree when the top layer is black or neutral gray, and drift apart in between. After a run of episodes built on one paper that fixed every operator exactly, soft light is the reminder: some blend modes are not standards at all, just conventions — one name worn by slightly different functions in different tools."

## Beat 4 — Modes Still End in Over (clip: beat4.mp4)
"A blend mode, by itself, computes only a color — a per-pixel function of two layers' values, with no opinion about shape or coverage. What puts that color into the picture is still alpha. In an editor, the mode's result is merged into the stack through the top layer's alpha, by plain over compositing: the reference description of the Normal mode is literally the top layer's color alone, merged into the bottom layer by over. So the two systems divide the work cleanly. Porter-Duff decides how coverages combine. Blend modes decide what color the combination carries. And one assumption hides inside every formula on the shelf. The formulas are defined on values from zero to one — the encoded values of an eight-bit editor, gamma-compressed numbers, not light. Multiply two encoded values and the answer is easy to compute and quietly wrong as physics, wrong in the same direction as every gamma-space blend: too dark, and off in hue. The modes were born in encoded space, and most tools still run them there. What that costs — and what the linear alternative looks like when alpha is doing the weighting — is the last episode of this section."

---

Draft facts, for the record: Wikipedia base — "Blend
modes" (blend modes in digital image editing and computer
graphics determine how two layers are blended with each
other; the default blend mode is simply to obscure the
lower layer with the top layer — see alpha compositing;
"in the formulas shown on this page, values go from 0.0
(black) to 1.0 (white)"). Claim by claim:

- Beat 1: plus is Porter-Duff's additive operator ("Alpha
  compositing": "in addition, plus defines additive
  blending"); Linear Dodge is the "Blend modes" name for
  the same sum ("The Linear Dodge blend mode simply sums
  the values in the two layers (also known as additive
  blending). Blending with white gives white. Blending
  with black does not change the image."). The headroom
  sentence is the H D R block's own established material
  (half-float values past one, tone mapping deciding the
  display value — Episodes 15–21), applied to the sum; no
  new number is asserted.
- Beat 2: Multiply — f(a,b) = ab; "the composite is
  darker, unless the pixel is white in either layer or
  black in both layers. Where either layer is white, the
  composite is the same as the other layer"; the mode is
  commutative. Screen — f(a,b) = 1−(1−a)(1−b); "the
  opposite of Multiply: wherever either layer was darker
  than white, the composite is brighter"; also
  commutative. The absorber/light reading of the pair is
  the standard physical interpretation of the two formulas
  (a multiply operand behaves as a transmittance fraction;
  screen is its complement) — stated in the narration as a
  reading ("reads like"), and flagged here as
  interpretation rather than quotation.
- Beat 3: Overlay "combines Multiply and Screen blend
  modes. Where the base layer is light, the top layer
  becomes lighter; where the base layer is dark, the top
  becomes darker; where the base layer is mid grey, the
  top is unaffected"; "an overlay with the same picture
  looks like an S-curve"; Overlay is not commutative. Hard
  Light is the same combination with the roles exchanged —
  the article calls the pair "commuted blend modes". Soft
  Light: "there are a variety of different methods of
  applying a soft light blend… All the flavors produce the
  same result when the top layer is pure black; same for
  when the top layer is pure neutral gray" — the
  Photoshop, Pegtop, illusions.hu and W three C formulas
  all appear in the article and differ between those fixed
  points, which is exactly what the narration claims.
- Beat 4: the Normal mode's formula is f(a,b) = b, and
  "the result is most typically merged into the bottom
  layer using 'simple' (b over a) alpha compositing… The
  compositing step results in the top layer's shape, as
  defined by its alpha channel, appearing over the bottom
  layer." The encoded-values bridge is the Dec 20, 2026
  mapping's own note on this article: its formulas are
  defined on encoded 0.0–1.0 values — the bridge into
  Episode 63.

Disagreements and loose ends, flagged rather than resolved:
(1) **Soft Light has no governing formula** — the one place
in the section where the sources themselves disagree
(Photoshop's formula has a known discontinuity of local
contrast at the midpoint; the W three C formula corrects
it and is used by Cairo and the PDF documentation). The
narration turns the disagreement into the beat's point
rather than picking a winner, and no formula is spoken.
(2) **Dissolve is omitted.** The article's second mode
(random per-pixel selection, no anti-aliasing, dither-based
in Photoshop) is a real member of the shelf but teaches
nothing about arithmetic or light; it is recorded here as
a deliberate omission, available if the owner wants the
shelf complete. (3) **The hue-family modes** (hue,
saturation, color, luminosity) are likewise omitted — they
operate on color-model components rather than on light,
and this episode's through-line is the arithmetic families.
(4) No claim was withheld as untraceable; the "stacked
filters" analogy in beat 2 is the only interpretive (rather
than sourced) sentence, flagged above.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): beat 1's narration no longer says light adds
"as this series established back in the Light episode" — Light
and Perception is Episode 100, AFTER this episode, so the claim
front-ran the series. The premise is genuinely taught earlier,
in Episode 2 (the color model episode: additive models start
from black and add light), and the line now anchors there: "as
this series established back in the color model episode". The
continuity note's claim that the premise was "Episode 100's… a
legitimate backward reference" is corrected the same way. (The
consistency pass also reported mojibake at this file's line 1;
byte inspection shows the em dashes there are valid UTF-8 —
no repair was needed.) No teaching content, facts or hedges
were changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 38 to Episode 51; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 51 to Episode 53; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 53 to Episode 62; in-text references updated by topic. No teaching content, facts or hedges changed.
