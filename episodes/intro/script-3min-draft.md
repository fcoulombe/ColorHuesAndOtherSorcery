# Episode 1 — Intro: expanded narration draft (targets the full 3:00)

Status: DRAFT, prepared Nov 25, 2026 — not recorded, not built.
The delivered Episode 1 runs 2:18 (138 s) at the series pace (atempo 0.92).
To land at ~3:00 (180 s) the narration needs ~166 s raw, i.e. about
+39 s ≈ +110 words over the current ~362. Additions below are marked
with [+ … +]. Everything else is the delivered script, word for word.
No new visuals needed: every beat's clip already loops to its narration.
Voice stays Helio (avocado_v2:MAI_03), same as the delivered episode.

## Beat 1 — Cold open: the question (clip: beat1.mp4)
"s R G B. That thing is pretty straightforward, right? That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest."

## Beat 2 — Five years of color hell (clip: beat2.mp4)
"Fast forward five years, and I am still trying to figure out s R G B, and everything else that spins around color science. Because colors are fundamental to computer graphics. You decode color from every image that comes in, and you encode it again on the way to the display. Get it wrong and you get noise, imprecision, clipping: bad visual quality that no algorithm downstream can undo. [+ And it is never just one render you redo. It is the whole shot, the whole sequence, sometimes the whole show — graded again, rendered again, reviewed again — because one conversion, somewhere upstream, quietly lied to you. +] You land one color fix, and you break three other use cases. That is color hell, my friend."

## Beat 3 — The paradox (clip: beat3.mp4)
"And here is the paradox. Most people think they understand colors. Deep down, they don't. So the whole topic gets neglected, kicked down the road, hacked and patched — until the very end, when someone finds the one edge case that makes bad colors a show-stopper. Then you are back-paddling, applying fixes that change colors not just on one product, but on a whole line of products."

## Beat 4 — Everything reads color differently (clip: beat6.mp4)
"Why is it this fragile? Because color is not one thing. Cameras and sensors interpret it differently. File formats store it differently. APIs, libraries, and hardware each read it their own way. And the standards keep evolving. [+ A new camera ships, a new display arrives, a new format lands — and the chain you finally got stable breaks again, in a new place, for a new reason. +] If you don't define color strictly, your whole pipeline suffers — quietly, at every step."

## Beat 5 — The Dress: it ends in a brain (clip: beat4.mp4)
"And at the receiving end sits the strangest part of the pipeline: your visual system. Everyone has one, and everyone's is slightly different. Remember the dress nobody could agree on — blue and black, or white and gold? Same image. Different colors. Because your brain is incredibly flexible: it involuntarily fills in information, guessing the light, before you ever see the result. [+ It is the same trick that keeps a white sheet of paper white at sunset and under office neon. Your brain discounts the light itself — and every brain discounts it a little differently. +]"

## Beat 6 — The promise (clip: beat6.mp4)
"So: same numbers, different colors. Same image, different brains. If you want to learn how to dig yourself out of color hell — how color actually works, from light, to numbers, to your screen — this is for you. Let's untangle it."

## Notes
- Beat 5's addition names the color-constancy effect behind the dress;
  the archived constancy clip (clips/beat5.mp4) could cover those lines
  if the beat ever gets a mid-beat cut. Not required for the rebuild.
- Expected runtime after rebuild: ~2:55–3:05 for both formats,
  with-intro versions ~3:01–3:11.
- To build: replace script.md's narration with this text, re-record the
  three changed beats (2, 4, 5), run build.py, re-verify, re-sync.
