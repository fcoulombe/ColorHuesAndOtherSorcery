# What is a Bayer Filter?

Episode 52 of the series (Cameras section; 172-episode order). Opens the
Cameras section's produced block, ahead of Demosaicing (Ep53), Camera
RAW (Ep54) and Exposure (Ep55). Commissioned Dec 30, 2026 (owner:
"Keep producing what you haven't produced"). Narration authored
Dec 30, 2026 to the length standard (~485 words, narration-only count
verified before recording); facts and hedges anchored in source.md.
Spoken forms: numbers as words; panels.py carries the DISPLAY form
for captions.


## Beat 1 — A Sensor That Cannot See Color (clip: beat1.mp4)
"Strip a camera sensor down to its working parts and it cannot see color at all. It is a grid of photosites — millions of tiny wells, each one counting the photons that fall into it. The count is a brightness and nothing more: ask a photosite what color the light was, and it has no answer. Silicon keeps no record of wavelength. So every color photograph begins with a polite fiction: the color is not measured everywhere. It is assigned — by a sheet of colored filters laid over the grid, one filter per photosite, deciding in advance which color each well is allowed to see."


## Beat 2 — Two Green, One Red, One Blue (clip: beat2.mp4)
"The sheet is a mosaic, and its pattern was settled in 1975. Bryce Bayer, at Eastman Kodak, patented a color imaging array that repeats a tile of four filters: red, green, green, blue. Half the photosites sit behind green, a quarter behind red, a quarter behind blue. The imbalance is the design. In Bayer's patent the green elements are the luminance elements — the brightness channel — and the red and blue are chrominance, the color difference. Human vision works the same way: we resolve fine detail mostly through a luminance signal dominated by green, and we are comparatively careless about where exactly the red and the blue fall. So the pattern spends its samples where the eye spends its attention: green, sampled twice as densely as either of the others."


## Beat 3 — What a Megapixel Really Counts (clip: beat3.mp4)
"Follow the arithmetic and a specification changes its meaning. A twenty-four megapixel sensor behind a Bayer filter measures twelve million green samples, six million red and six million blue. Every pixel in the file it feeds holds exactly one measured color; the other two were never recorded at that spot. Bayer's tile is not the only arrangement — it is the dominant member of a family. Fujifilm's X-Trans scrambles the pattern into a six-by-six block so no row or column lacks any color. Some phone sensors group four same-colored sites together. Foveon sensors refuse the mosaic entirely and stack their colors in layers. But the bargain is the same everywhere: one sensor, one color per site, and a debt of missing information."


## Beat 4 — The Debt (clip: beat4.mp4)
"The mosaic is not free. Each filter passes its own color and absorbs the rest, so at every photosite roughly two-thirds of the arriving light is turned away before it can be counted — color is bought with sensitivity. And what the sensor hands over is not a picture. It is a checkerboard of single-color measurements, a grayscale-looking field whose pattern only a computer can read as color. The photograph does not exist yet. Two of every three color values in it still have to be estimated — invented, carefully, from the neighbors. Next, the estimation itself: demosaicing."
