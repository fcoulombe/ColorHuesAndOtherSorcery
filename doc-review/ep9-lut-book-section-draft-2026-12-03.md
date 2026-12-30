# Ep9 — manuscript section draft (Dec 3, 2026)

DRAFT for the owner's approval. NOT yet added to the Google Doc — the
Doc stays untouched until he approves this text.

Placement: the manuscript's SDR tab, as a new section after the
"Transfer: Gamma → sRGB" material, titled "Lookup tables". The
manuscript has NO LUT coverage at all (verified Dec 3, 2026 — zero
hits in the full text extract), so this section is written from
scratch rather than paraphrased. It is the book companion to Episode
9, "What is a LUT?", and it sits where it sits for a reason: the
transfer functions just covered are the first thing most pipelines
bake into a table, and the graphics-API section that follows is
about hardware performing fixed conversions — a LUT is the general
case, any transform baked for the hardware to apply. Owner's
directions folded in: the math-vs-table trade-off is treated at book
depth, and the artistic uses are a theme in their own right, not a
list — the section argues the duality explicitly. Terminology
follows the owner's reference, the Wikipedia "3D lookup table"
article (trilinear as the common interpolation, 33×33×33 as the
canonical cube, 10-bit log in, the digital-intermediate history).

---

## Lookup tables

Every transform in this tab so far is arithmetic: a matrix multiplies the color, a transfer function raises each channel to a power or runs it through the piecewise sRGB curve. A renderer evaluates that arithmetic per pixel, per frame. A **lookup table** (LUT) refuses to. It evaluates the transform once, ahead of time, on a spread of input colors, and stores the answers. From then on, applying the transform to a pixel is not a computation but a read: the input color indexes the table, and the stored output color comes back. The trade is the oldest one in computing — memory, spent once, buys back arithmetic that would otherwise be spent forever.

The idea's historical home is the film **digital intermediate** (DI) chain: negative scanned to data, graded on a computer, and printed back to film. Every device and every stage in that chain had to agree on what the grade did to the picture, and the LUT was the agreement made portable — one table that told each machine what the colorist's choices produced. That origin explains two habits that survive today: LUTs are treated as deliverables, files with names and versions, and the classic input to a 3D LUT is a **log-encoded image at 10 bits per component**, the scanning encoding of the DI era, with the table's output written unchanged into the display buffer.

**One dimension: curves as tables.** A 1D LUT is one list of output values per channel — a curve, stored as samples instead of as a formula. The transfer functions above live naturally in this form: the sRGB curve, a gamma power, a contrast S-curve are all per-channel functions, and a table with enough entries reproduces any of them to whatever precision the entries carry. What a 1D LUT cannot express is any transform in which the channels interact. A matrix mixes channels; so does a change of primaries, or a saturation adjustment done properly. No set of three independent lists can hold those, because the output for red depends on the green and blue that arrived with it. Cross-channel transforms need the table to grow dimensions.

**Three dimensions: the lattice.** A 3D LUT is a lattice of output RGB values indexed by input RGB: a cube of stored colors spread over the RGB cube, one entry at each lattice point. The input color is a point inside that cube, and the output is read from the lattice points around it. Practical cubes run 17, 33 or 65 points per side; **33×33×33 is the canonical size in practice** (35,937 entries — about 210 KB stored as 16-bit components, against ≈1.6 MB for 65³). An input color almost never falls exactly on a lattice point, so the reader **interpolates**. Most products use **trilinear** interpolation, blending the eight corners of the small cell containing the point, weighted by the point's fractional position on each axis. Some grading tools instead use **tetrahedral** interpolation, which splits the cell into tetrahedra and blends the four corners of the one containing the point — fewer samples, and no preference for the cube's axes. Either way, the stored transform is only ever sampled at the lattice; everything between points is an approximation of it.

**The table in hardware.** A 3D LUT is, structurally, a 3D texture — and modern GPUs treat it as one. The texture units that filter a sampled texture perform the trilinear blend as part of the fetch, so applying a 33³ LUT to a frame is a single texture read per pixel: full HD frames are graded this way at 60 frames per second and beyond, in games and in grading software alike. The table also lives further down the chain. Monitor **display controllers** carry their own 3D LUTs, which is how calibration works in practice: profiling software measures the panel, computes the correction, and loads it into the display, after which every application benefits without knowing the table exists. Graphics APIs expose the same split the sRGB section described — a fixed conversion the hardware owns, versus a general transform the application supplies — and the LUT is the general transform's standard container.

**Table or math?** Neither wins outright; they are good at opposite things, and production pipelines use both, sometimes for the same transform at different stages.

- *Exactness.* The formula is the transform; the table is a sampling of it. Between lattice points the table interpolates, and a coarse lattice on a steep curve shows the error as banding in smooth gradients. Math has no such error term.
- *Flexibility.* A formula is parametric: change the exposure or the gamma constant and every output updates, live. A LUT freezes its parameters at bake time — change one and the table is baked again. Animation and interactive tuning belong to math; a settled transform belongs in a table.
- *Footprint.* A formula costs no memory. A 65³ cube costs megabytes and the memory bandwidth to read it — trivial on a GPU, not nothing on small hardware.
- *Speed.* This is the table's home ground. A chain of transforms — matrix, transfer curve, tone map, gamut map — is a pile of arithmetic per pixel; baked into one LUT, the whole chain is a single read, with the interpolation thrown in by the texture hardware. The longer and more expensive the chain, the more the table wins.
- *Provenance.* A table does not care where its numbers came from. A transform with no formula at all — the measured response of a particular film stock, a panel's measured behaviour, a colorist's grade — cannot be evaluated by math, because there is no equation. It can always be tabulated: sample it, store it, read it back.

**The look in a file.** That last property is why the LUT escaped engineering. A colorist's grade, exported as a `.cube` file, is not a description of the look — it *is* the look, a creative artifact that can be emailed, versioned and applied identically everywhere. Film-stock emulation is distributed as LUTs. A production's signature grade is carried as one: the **show LUT** is loaded into the on-set monitors, so the director watches the intended final image while the camera records flat, log-encoded footage that keeps every option open — the table is applied to the monitoring path only, never to the negative. Game studios art-direct with the same mechanism, grading a scene's entire mood into one 3D texture the engine samples per pixel. Photographers' presets are 1D-and-3D LUTs under a friendlier name. The duality is the point: one mechanism, a lattice of stored answers, serves the engineer who needs an accurate mapping and the artist who needs a look to survive the trip from their screen to everyone else's.

**Limits.** A LUT is a snapshot, not the transform itself. It knows nothing about the image it is applied to: no spatial information (a vignette or a local correction cannot live in one), no scene adaptation (the same input color gets the same output in a dark scene and a bright one), and no answers outside its domain — an input beyond the cube's range clamps to the face of the cube, which is why HDR transforms with wide input ranges strain the format and why the lattice density is a real quality decision, not a file-size preference. Within those limits, the table is the fastest, most portable way yet found to make a color transform — or a look — behave like a fact instead of a computation.
