# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping

Color Fundamental arc, Episode 6. Source: source.md in this folder (the Doc's
"Color Fundamental" tab, Dynamic Range / Gamma–BT.1886 / Tone mapping
sections), paraphrased into spoken narration — never read verbatim.
Voice: Helio (avocado_v2:MAI_03), assembled at atempo 0.92 like Episodes 1–5.
Acronyms are written spaced or spelled out for the TTS voice ("S D R",
"B T eighteen eighty-six"); panels.py carries the display version for
captions. Narration: ~460 words, 6 beats.

## Beat 1 — Dynamic range: count in stops (clip: beat1.mp4)
"Dynamic range is a ratio: the largest value a system can handle, divided by the smallest. For light, we usually count it in stops. One stop is a doubling of light. Two stops, four times as much. Ten stops, about a thousand times. A real scene at sunset can hold fourteen stops or more, from deep shadow to the bright sky. That gap, between the brightest and the darkest, is the range everything else has to fit."

## Beat 2 — The squeeze (clip: beat2.mp4)
"Here is the problem. Cameras can capture all of that, and files can keep it — but an S D R screen can't show it all. A good S D R display might manage eight or nine stops. The scene has fourteen. So somewhere between the world and your screen, the range has to shrink. That shrinking is called dynamic range compression. Done badly, shadows crush to black and highlights blow out to white. Done well, everything survives, just closer together."

## Beat 3 — Gamma: a deliberate bend (clip: beat3.mp4)
"The oldest tool for that squeeze is gamma. Gamma is a power law: V out equals A times V in, raised to the power gamma. With A equal to one, input and output both live between zero and one. Raise the power, and the midtones and shadows lift or sink, while black stays black and white stays white. Gamma is not a flaw in old screens. It is a deliberate bend, applied on purpose."

## Beat 4 — Why gamma works: your eyes (clip: beat4.mp4)
"Why bend the signal at all? Because your eyes do something similar. Human brightness perception follows roughly a power function. You are far more sensitive to small differences in the dark than in the bright. In shadow, a tiny step is obvious. In bright light, the same step is invisible. So gamma encoding spends the limited bits where your eyes notice, and saves them where they do not. Without it, highlights hoard bits nobody can see, and the shadows fall apart into visible bands."

## Beat 5 — BT.1886: gamma as the transfer function (clip: beat5.mp4)
"Last episode we met the transfer functions that move light into numbers and back. Gamma is the transfer function of the S D R world. The reference display standard, B T eighteen eighty-six, defines the display side as a pure power law with a gamma of two point four. That number is no accident: it approximates the response of the old C R T tubes every early display was built around. Every S D R screen you own is graded against it."

## Beat 6 — Tone mapping (clip: beat6.mp4)
"Tone mapping is the modern, smarter squeeze. Instead of one fixed curve for everything, it maps a high dynamic range scene into the limited range of a display, scene by scene. The goal is not just to fit the numbers. It is to preserve the detail and the color appearance of the original: texture in the clouds, faces in the shade. And it protects the highlight headroom, the brightest part of the scene, rolling it off gently instead of clipping it flat to white."

## Beat 7 — The toe and the shoulder (clip: beat7.mp4)
"That gentle roll-off has a name, and so does its twin at the bottom. Filmic curves borrow their anatomy from film. The high end of the curve is the shoulder: instead of running straight into the ceiling and clipping, it bends, compressing the brightest highlights. The low end is the toe: it flattens gradually, compressing the deepest shadows instead of dropping them off a cliff. The middle stays straight, so mid-tones keep their normal contrast. And this is how you reach more stops. The stops beyond the display's range are not thrown away — they are squeezed into the toe and the shoulder, several stops of highlight folded into the roll-off. They carry less separation than mid-tones, but they survive. Gentle beats gone."
