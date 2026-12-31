# What is Linear Light?

Episode 143 of the series (Blend Modes atlas, Episodes 134–158; final order per build-tools/sections.json, 172-episode map). Authored Dec 30, 2026 under the owner's commission of the same day ("Keep producing what you haven't produced"). Atlas entry template: (1) the formula; (2) its neutral element; (3) darkens, lightens, or both; (4) separable or non-separable; (5) where editors expose it; (6) behaviour in linear and HDR data. Facts, hedges and withheld claims are anchored in source.md. Spoken forms are the script's own; panels.py carries the DISPLAY form for captions.

## Beat 1 — The Weld, by Brightness (clip: beat1.mp4)
"Linear light is vivid light's sibling: the same weld at middle gray, built from the additive family instead of the division family. Below the seam it is linear burn; above it, linear dodge — the two modes from earlier in this atlas that add and subtract whole ranges. A top color of fifty percent gray is again the neutral point, where both halves hand the backdrop back untouched."

## Beat 2 — One Line, No Curves (clip: beat2.mp4)
"Write the weld out and something rare happens: the two halves are the same line. Below the seam, the result is the backdrop plus twice the top color, minus one. Above the seam, it is the backdrop plus twice the top color, minus one. Linear light is a single shift: the backdrop, raised or lowered by the top color's distance from middle gray, and clamped at the ends. No division, no product — of all the contrast-group modes, this is the one a single addition describes completely."

## Beat 3 — A Fixed Rate, Both Ways (clip: beat3.mp4)
"That simplicity has a price, and the price is the one linear burn taught: the shift spends brightness at a fixed rate. A top color a quarter below the seam drags every channel down by half the range, whatever the backdrop held — shadows do not darken, they end, half a range early. A top color above the seam lifts by the same fixed amount, and highlights clip at white with the same indifference. Adobe's description says the weld works by brightness rather than contrast, and the arithmetic agrees: nothing is scaled, so nothing is preserved proportionally."

## Beat 4 — A Photoshop Native (clip: beat4.mp4)
"Linear light never made it into the web's specification, or the P D F blend list. It is a Photoshop native, filed in the contrast group, and carried into Gimp, Krita and the other editors that mirror Photoshop's shelf. And it shares linear burn's exile: the minus one at the heart of the weld is one unit of the old range, so in H D R data the shift that once crossed the whole picture becomes a nudge — and Photoshop accordingly keeps linear light out of its thirty-two-bit mode. Next, the weld learns to switch parents entirely — darken and lighten take their turns at the seam. Pin light."
