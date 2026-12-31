# What is Vivid Light?

Episode 142 of the series (Blend Modes atlas, Episodes 134–158; final order per build-tools/sections.json, 172-episode map). Authored Dec 30, 2026 under the owner's commission of the same day ("Keep producing what you haven't produced"). Atlas entry template: (1) the formula; (2) its neutral element; (3) darkens, lightens, or both; (4) separable or non-separable; (5) where editors expose it; (6) behaviour in linear and HDR data. Facts, hedges and withheld claims are anchored in source.md. Spoken forms are the script's own; panels.py carries the DISPLAY form for captions.

## Beat 1 — Two Modes, Welded at Gray (clip: beat1.mp4)
"Vivid light is not one mode but two, welded at middle gray. Below the weld, it is color burn; above it, color dodge — and the top color alone decides which. A top color of exactly fifty percent gray is the seam, and the mode's neutral color: burn against a doubled one, and dodge against a doubled zero, both hand the backdrop back untouched. Everything the atlas has built about burn and dodge — the divisions, the clamps, the cliffs — is inherited here, at double strength."

## Beat 2 — Burn Below, Dodge Above (clip: beat2.mp4)
"The construction doubles the top color's distance from the seam. A top value of a quarter is fed to color burn as a half; a top value of three quarters is fed to color dodge as a half. So the lower half of the top range drives burn from its neutral white down toward its black end, and the upper half drives dodge from its neutral black up toward its white end. At the extremes the parents reach their own extremes: a top color near black burns almost everything to the floor, and a top color near white dodges almost everything to the ceiling — the full force of both parent modes, compressed into half the range each."

## Beat 3 — Contrast, Pushed Both Ways (clip: beat3.mp4)
"Adobe describes the weld in the language of contrast: below middle gray the mode increases contrast, like a burn; above it, contrast decreases, like a dodge. Because each channel crosses the seam on its own, a single colored pixel can burn one channel while dodging another — hues do not merely shift, they can split. The result is fiercer than either parent alone: saturation surges, shadows and highlights both crush, and detail near the extremes is divided away from both directions at once."

## Beat 4 — A Photoshop Native (clip: beat4.mp4)
"Vivid light never made it into the web's specification, or the P D F blend list. It is a Photoshop native, filed in the contrast group beside overlay, soft light and hard light, and carried into the editors that mirror Photoshop's shelf. Its parents are zero-to-one creatures, and the weld inherits their limit: Photoshop does not offer vivid light in its thirty-two-bit mode. What the weld buys is a single run from burn to dodge with a neutral middle — the atlas's first mode keyed to gray. Its sibling weld spends brightness instead of contrast. Linear light."
