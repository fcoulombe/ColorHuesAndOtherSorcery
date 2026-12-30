# What is Lanczos Resampling? — narration script (Ep103)

Rueful Umbrella takes, one per beat. Word count (narration only): 546.

## Beat 1 — The Perfect Curve

There is a perfect reconstruction filter.

If the samples kept everything slower than half the sampling rate, one curve rebuilds the signal exactly: the sinc — sine of pi x over pi x — an endless ripple of shrinking lobes.

Lay a copy on each sample, scaled by its value, add them up, and the original signal reappears between the samples.

This section has been spending that perfection down: the tent, the cubics — every filter a cheaper stand-in for the sinc.

The sinc itself is unusable for one reason: it never ends.

Its lobes decay so slowly that every output pixel would need every sample in the image, every time.

Perfection needs a window.


## Beat 2 — Cut Down to Size

The window is a second sinc.

Multiply the sinc by another sinc, stretched — positive at the center, through zero exactly a samples out — and the product keeps the true sinc's shape inside, and is exactly zero outside it.

The stretch, a, is the only choice, and it is a small integer.

A equals two keeps the central lobe and one negative lobe on each side: a curve four samples wide, sixteen samples under every pixel of a picture.

A equals three keeps one lobe more on each side: six samples wide, thirty-six under a pixel.

Both are named for Cornelius Lanczos, whose window this is — and both pass through the samples untouched, since the kernel is zero at every whole sample but the center: an output that lands on an input copies it.


## Beat 3 — The Ringing Tax

The negative lobes are the product and the price.

They are what let Lanczos hold detail the cubics dissolve: shrunk to a third, the ivy wall keeps four fifths of its fine detail under two lobes — and all of it, and then some, under three.

But a negative weight can push a rebuilt value below the darkest sample beside it, or above the brightest: on this rooftop edge, three lobes dip three point eight percent under the darkest sample read.

That is ringing, and real tools clamp it back into range.

Shrinking costs more, too: reduce by three, and the kernel stretches threefold — the two-lobe footprint under each output pixel grows from sixteen samples to a hundred forty-four.

In nineteen ninety, Turkowski's tables found Lanczos keeping more of the passing band than everything but the box, and cutting more of the stopped band than everything but one Gaussian — three lobes closest to the ideal shape.


## Beat 4 — Where It Lives

The field kept it.

Experiments at Ampex in nineteen seventy-nine, reported by Turkowski, had found the Lanczos-windowed sinc the best compromise of aliasing, sharpness, and minimal ringing of the filters they tried.

Shrink a photograph in ImageMagick without choosing a filter, and Lanczos is the default it reaches for.

ffmpeg's scaler offers it by name, its width a parameter defaulting to three.

On the graphics card it runs as a shader: mpv scales with it — and when AMD built the upscaler inside FidelityFX Super Resolution, its kernel began as an approximation to the two-lobe Lanczos, clamped to the neighborhood's own range against the ringing.

The texture unit still cannot afford it.

Everything with a budget can.

What sampling threw away before any filter ran has a name — and it opens the next episode: aliasing.

