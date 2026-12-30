# Intro — 3-minute episode blueprint (rework draft)

Source: the Doc's Intro tab, reworked AS AN EPISODE BLUEPRINT, not as book prose.
Format follows the "What's a Color Model" episode: ~450 words of narration ≈ 3 minutes,
one visual idea per beat, voiceover does the explaining, visuals carry one concept each.
His anecdote, his voice, his "color hell" — kept. Repetition cut, bullet list turned into
a visual chain, the Dress moved from apologetic ending to the closing question.

## Beat 1 — Cold open: the question (0:00–0:30)
VISUAL: Two people at a monitor full of color controls. One turns to the other.
No faces talking to camera — over-the-shoulder, screens visible.
NARRATION: "'sRGB. That thing is pretty straightforward, right?' That is the question
that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many
color battle scars. And that picked my interest."

## Beat 2 — Five years of color hell (0:30–1:05)
VISUAL: A fix lands on one screen — and three other screens/products shift color and break.
A calendar flipping: 5 years.
NARRATION: "Fast forward five years, and I am still trying to figure out sRGB, and
everything else that spins around color science. Because colors are fundamental to
computer graphics. You decode color from every image that comes in, and you encode it
again on the way to the display. Get it wrong and you get noise, imprecision, clipping:
bad visual quality that no algorithm downstream can undo. You land one color fix, and
you break three other use cases. That is color hell, my friend."

## Beat 3 — The paradox (1:05–1:35)
VISUAL: A production timeline: color greyed out / skipped at every stage, then a red
SHOW-STOPPER flag slamming down at the very end, everyone scrambling backwards.
NARRATION: "And here is the paradox. Most people think they understand colors. Deep
down, they don't. So the whole topic gets neglected, kicked down the road, hacked and
patched — until the very end, when someone finds the one edge case that makes bad
colors a show-stopper. Then you are back-paddling, applying fixes that change colors
not just on one product, but on a whole line of products."

## Beat 4 — Everything reads color differently (1:35–2:05)
VISUAL: One photo travelling left to right: camera sensor → file → GPU/API → display.
At each hop, the colors visibly shift a little. Labels appear per hop.
(This replaces the 8-bullet list.)
NARRATION: "Why is it this fragile? Because 'color' is not one thing. Cameras and
sensors interpret it differently. File formats store it differently. APIs, libraries,
and hardware each read it their own way. And the standards keep evolving. If you don't
define color strictly, your whole pipeline suffers — quietly, at every step."

## Beat 5 — The Dress: it ends in a brain (2:05–2:40)
VISUAL: The dress photo, large. It flips between the blue/black and white/gold readings.
Then a pull-back: light → eye → brain, the brain "filling in" the lighting.
NARRATION: "And at the receiving end sits the strangest part of the pipeline: your
visual system. Everyone has one, and everyone's is slightly different. Remember the
dress nobody could agree on — blue and black, or white and gold? Same image. Different
colors. Because your brain is incredibly flexible: it involuntarily fills in
information, guessing the light, before you ever see the result."

## Beat 6 — The promise (2:40–3:00)
VISUAL: The dress settles. The chain from Beat 4 reappears, this time each hop locking
into place, colors stable end to end.
NARRATION: "So: same numbers, different colors. Same image, different brains. If you
want to learn how to dig yourself out of color hell — how color actually works, from
light, to numbers, to your screen — this is for you. Let's untangle it."

## Notes for production
- No presenter to camera anywhere (learned from the color-model episode: generated
  presenters don't lip-sync to the voiceover). People only as silhouettes / over-shoulder
  in Beat 1, or none at all.
- The dress photo is copyrighted (not Wikimedia-free) — for a published episode,
  recreate the phenomenon with an original ambiguous-lighting photo, or license it.
- Narration ≈ 450 words. At the episode pace used before (slightly slowed TTS),
  this lands at ~2:55–3:05.
