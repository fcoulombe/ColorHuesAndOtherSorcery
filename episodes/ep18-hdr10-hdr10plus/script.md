# Episode 18 — What is HDR10 and HDR10+?

Displayed as Episode 18. HDR-arc episode (owner decision, Dec 6, 2026:
the series was missing a dedicated HDR10/HDR10+ episode), inserted
before Episode 19 (What is Dolby Vision?), after Episode 17 (What is
HLOG?). 30-episode order, Dec 6, 2026. Script is the owner-approved
draft of Dec 6, 2026
(files/doc-review/ep18-hdr10-script-draft-2026-12-06.md), used
verbatim; production approved by the owner Dec 6, 2026 (he approves
by watching the built video). Narration 721 words, 4 beats. "H D R
ten", "H D R ten plus", "S T twenty eighty-six" and "S T twenty
ninety-four forty" are spelled for the TTS voice; panels.py carries
the display version for captions (HDR10 / HDR10+ / ST 2084 / ST 2086
/ ST 2094-40 / MaxCLL / MaxFALL / Rec.2020). No episode number is
spoken anywhere in the narration, and the next episode is pointed
at, never named (beat 4's closing lines).

## Beat 1 — The open baseline (clip: beat1.mp4)
"The H D R episode left two names sharing a single beat: H D R ten and H D R ten plus. This episode gives them their own. Start with H D R ten. In twenty fifteen, the Consumer Electronics Association — the body now called the Consumer Technology Association — announced it — not a new technology, but a profile: a fixed recipe assembled from parts this series has already met. The P Q curve, S T twenty eighty-four, from the P Q episode. Rec. twenty twenty colour. Ten bits. And one new ingredient: metadata — a small block of numbers that travels with the picture and describes it. The recipe was open, and free for anyone to build to. It became the floor of the whole industry: the mandatory baseline of Ultra H D Blu-ray — every H D R disc carries it, and every player has to play it — and the one H D R format every H D R display is expected to play. Whatever else a screen supports, it supports this."

## Beat 2 — Metadata steers the curve (clip: beat2.mp4)
"The new ingredient is the metadata, so take it apart. It comes in two parts. The first, standardised as S T twenty eighty-six, describes the mastering display — the screen the film was finished on: its red, green and blue primaries, its white point, and the brightest and darkest light it could show. The second part describes the film itself: Max C L L, the single brightest pixel anywhere in it, and Max F A L L, the brightest frame average in it. Now the key point: none of this touches the pixels. A P Q picture is absolute — every value is a real brightness, up to ten thousand nits. Your television almost certainly cannot reach the brightness the master used, so before it can show anything, it has to re-plan the picture for its own, smaller range. That re-planning is tone mapping, and the metadata is its input. Knowing where the mastering display topped out, and where the film itself actually tops out, the television draws its curve between those numbers and its own peak: faithful where it can be, rolling off smoothly where it cannot. Without the metadata, it would be guessing — clipping everything above its own peak, or squashing the whole picture down and making everything dim. The metadata changes no pixel. It steers the calculation every pixel passes through."

## Beat 3 — Scene by scene (clip: beat3.mp4)
"But one description has to serve the whole film, and films are not uniform. Picture a film mastered at four thousand nits for the sake of one explosion, and otherwise lit by candlelight. The static curve is planned around the explosion. Scene after scene of candlelight is then squeezed into the bottom of a range it never uses — dimmer and flatter than it was mastered. The description is true. It is just true about the wrong scene. In twenty seventeen, Samsung, Panasonic and Twentieth Century Fox formed an alliance around the fix: H D R ten plus, its dynamic metadata standardised as S T twenty ninety-four forty — open and royalty-free, like H D R ten itself. The fix is to stop describing the film once, and start describing it scene by scene. At mastering, every scene is measured and given metadata of its own: its brightest pixel, its average brightness, how its light is spread between dark and bright, and parameters for the tone curve itself. The metadata now updates at every cut, and the display re-draws its curve for the scene it is actually showing. The candlelit scene is planned as a candlelit scene. The explosion is planned as an explosion."

## Beat 4 — An extra layer (clip: beat4.mp4)
"And here is the part that let it spread: H D R ten plus is H D R ten, plus a layer. Underneath the dynamic metadata sits the same P Q picture, carrying the same static metadata as always. A display that only speaks H D R ten never sees the extra layer at all. It reads the static numbers and tone-maps the way it always did — the same stream plays, correctly, on the older screen. A display that speaks H D R ten plus reads the layer too, and re-plans at every scene. Nothing about the picture changed. What changed is how much of the plan travels with it: one description for the whole film, or a fresh one at every cut. One dynamic-metadata system remains — the one that came before all of this, and the one that is not open. That is the next episode."
