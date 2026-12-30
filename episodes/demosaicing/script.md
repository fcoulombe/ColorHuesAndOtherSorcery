# What is Demosaicing?

Episode 53 of the series (Cameras section; 172-episode order).
Follows the Bayer Filter (Ep52), ahead of Camera RAW (Ep54).
Commissioned Dec 30, 2026 (owner: "Keep producing what you haven't
produced"). Narration authored Dec 30, 2026 to the length standard
(~480 words, narration-only count verified before recording); facts
and hedges anchored in source.md. Spoken forms: numbers as words;
panels.py carries the DISPLAY form for captions.


## Beat 1 — Two Missing Colors at Every Pixel (clip: beat1.mp4)
"Open a raw capture before any processing and there is no photograph — only the mosaic: each photosite holding one color's brightness, red here, green there, blue further on. A finished pixel needs all three. So two of the three values at every single pixel are missing, and they are missing in a pattern: a red site has green neighbors on four sides and blue on the diagonals. Demosaicing is the reconstruction — the set of algorithms that estimates the two absent colors at every photosite, turning a checkerboard of measurements into the continuous image the eye expects."


## Beat 2 — Borrowing from the Neighbors (clip: beat2.mp4)
"The simplest estimate is an average. To find the green value at a red photosite, average the four green neighbors around it; the blue comes from the four diagonal blues. That is bilinear demosaicing, and it works because the world is locally smooth — a surface rarely changes its color between one photosite and the next. Green is the easy channel: it was sampled twice as densely, so its reconstruction is nearly a formality, and with it the image's detail, since detail rides on the green-fed luminance. Red and blue, sampled at half the density, come back softer — the first hint that this reconstruction has failure modes."


## Beat 3 — Edges Are Where It Lies (clip: beat3.mp4)
"Averaging fails exactly where the picture gets interesting: at edges. Blend across a hard border and the estimate invents colors that were never there — false color fringes along high-contrast edges, and a zipper of alternating tints crawling down straight lines. Better algorithms refuse to average blindly. They measure the gradients around each site and interpolate along an edge, never across it, so the border survives the reconstruction. Fine repeating detail defeats even that: photograph a fabric weave near the pattern's own frequency and the two grids beat against each other into moiré — rainbow ripples that belong to no thread in the cloth. It is why many cameras lay an optical low-pass filter over the sensor, a deliberate slight blur, trading a whisper of sharpness for silence from the artifacts."


## Beat 4 — The Invisible Half of Every Photograph (clip: beat4.mp4)
"None of this is visible in the finished picture, and all of it is in there. Every JPEG a camera has ever written passed through a demosaicing — in the camera's processor if the shot was saved as JPEG, in a converter if it was saved raw — and the quality of that one step is written into the edges of everything you shoot. Two converters fed the same raw file will hand back visibly different pictures, because the measurements are fixed but the estimates are a choice. The sensor proposes; demosaicing disposes. And there is a way to keep the proposal itself, untouched, and make the choices later. Next: the file that keeps the mosaic — camera raw."
