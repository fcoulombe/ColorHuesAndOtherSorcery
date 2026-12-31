# What is Linear Burn?

Episode 137 of the series (Blend Modes atlas, Episodes 134–158; final order per build-tools/sections.json, 172-episode map). Authored Dec 30, 2026 under the owner's commission of the same day ("Keep producing what you haven't produced"). Atlas entry template: (1) the formula; (2) its neutral element; (3) darkens, lightens, or both; (4) separable or non-separable; (5) where editors expose it; (6) behaviour in linear and HDR data. Facts, hedges and withheld claims are anchored in source.md. Spoken forms are the script's own; panels.py carries the DISPLAY form for captions.

## Beat 1 — Addition, Run Backwards (clip: beat1.mp4)
"Linear burn is color burn with the division taken out. Add the two colors, channel by channel — then subtract one: the whole range, once. That subtraction is the burn. A white top layer adds a full range and takes it away again, so white is this mode's neutral color, and the backdrop passes through. Anything less than white leaves the sum short, and the backdrop darkens by exactly the shortfall — until it reaches the floor."

## Beat 2 — Darker Than Multiply (clip: beat2.mp4)
"The floor arrives early, and it arrives often. Two mid grays — a half plus a half, minus one — make zero: black, from two colors that were nowhere near it. Set linear burn beside multiply, the gentler darkener waiting later in this atlas, and the subtraction is darker every time: for any two values in the range, the sum minus one never exceeds the product. The two agree only when one side is white. Everywhere else the subtraction wins, because it spends the backdrop's brightness at a fixed rate instead of a proportional one."

## Beat 3 — A Photoshop Native (clip: beat3.mp4)
"Unlike darken and color burn, linear burn never made it into the web's specification, or the P D F blend list. It is a Photoshop native, filed in the darken group beside its cousins, and carried into Gimp, Krita and the other editors that mirror Photoshop's shelf. Its arithmetic is the additive family's, run in reverse: linear dodge — which this series met as plus, back in the alpha section — adds the layers and subtracts nothing. Linear burn is that same sum with the whole range taken back out; said the other way round, it is the backdrop minus the top color's complement."

## Beat 4 — The One It Cannot Outgrow (clip: beat4.mp4)
"In linear data the addition itself is at home: adding light is the one thing linear values are for. What dates the mode is the constant. Subtracting one means subtracting one unit of range. In an eight-bit editor, one is white, and the burn is total. In an H D R scene a pixel can hold a hundred, and subtracting one singes almost nothing — the burn depth stays nailed to the old white point while the scene's range grows past it. Photoshop keeps the mode out of its thirty-two-bit list, and the formula explains the exile. Next, the atlas stops judging channels one at a time, and puts the whole color on trial. Darker color."
