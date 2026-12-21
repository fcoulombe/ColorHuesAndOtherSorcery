# What is OpenEXR?

The file-format episode of the Ep21 split (owner decision F,
Dec 20, 2026; plan: files/doc-review/ep21-split-plan-2026-12-20.md;
draft: files/doc-review/ep22-openexr-script-draft-2026-12-20.md,
approved for production Dec 20, 2026). It follows "What is HDR
Color Data?" by topic — the number's file home, after the number
itself — never by position. (Its flat number is assigned by
build-tools/sections.json; the codec-section restructure of
Dec 20, 2026 — decision H — places it in the Image Codecs section
immediately before BC6H.)

The episode teaches one file format: what it stores (half float
as a native pixel type, arbitrary named channels in layers), how
it lays pixels out (scan lines, tiles, multi-part files, deep
data), how it squeezes (the named compression shelf — Piz, zip,
run-length; B44, PXR24, DWA), its history (Industrial Light &
Magic, 1999 → open source 2003 → Academy Software Foundation),
and the ACES container (SMPTE ST 2065-4) that sits on top of it.
It does NOT teach the general codec recipe, and it does not
explain RGBM's or BC6H's mechanisms — RGBM is named only in the
closing handoff, BC6H not at all. Facts are anchored in the
draft's Draft facts (Wikipedia "OpenEXR" traced to the OpenEXR
Technical Introduction, ILM's history page, the Academy Software
Foundation, and SMPTE ST 2065-4). Spoken forms per the approved
draft: "Piz" as a name, "B forty-four", "P X R twenty-four",
"D W A"; "H D R", "G P U", "R G B M", "Open E X R" and "E X R"
are letter-spaced for the TTS voice; panels.py carries the
display version for captions (HDR / GPU / RGBM / OpenEXR / EXR /
B44 / PXR24 / DWA / Rec.709 / ACES).

## Beat 1 — A Format from a Film Studio (clip: beat1.mp4)
"Half float needed a home on disk: a file that stores light the way a renderer produces it — linear, unclamped, with stops to spare. On disk, half float has a home that was designed around it: Open E X R. Industrial Light and Magic built the format for movie production, and released it as open source in two thousand and three. The work had started in nineteen ninety-nine, inside the studio, for its own pictures — and the studio has reached for it on every production since. They gave it away under a free licence, and the industry took it: it became the standard H D R file of film and visual effects, its creators picked up an Academy Award for technical achievement, and today the format is looked after in the open, by the Academy Software Foundation. Why did a film studio's house format win? Because film needed both ends at once: the range of scanned film and rendered light, with fine steps where the eye looks for them."

## Beat 2 — As Many Channels as the Work Needs (clip: beat2.mp4)
"Half is a native pixel type in the format, next to thirty-two-bit float for the channels that need more, like depth. And a file is not limited to four channels: it carries as many named channels as the work needs — depth, motion vectors, mattes — with compression that is mostly lossless. Each channel picks its own type: half for color, thirty-two-bit float for depth, plain integers for labels like object I Ds, where a value names a thing instead of measuring it. Channels group into layers by name — the beauty pass here, one light's contribution there — and a compositor can reach in and rebalance a single layer without rendering anything again. One file can even hold two views at once, left eye and right eye, for stereo work. And the header is a notebook as well as a label: it can carry the camera's position, the color timing of the day, even a note saying exactly which primaries its red, green and blue mean. Leave that note out, and readers assume Rec. seven oh nine."

## Beat 3 — Scan Lines, Tiles, and Deep Pixels (clip: beat3.mp4)
"The pixels themselves can be laid out two ways. As scan lines: row after row, top to bottom, the way a frame is read out. Or as tiles: a grid of small rectangles, so a program can jump straight to the one patch of the picture it needs. A tiled file can also carry its own smaller copies — the whole mip chain, in the same file — ready for a renderer to use as a texture. And since two thousand and thirteen, one file can hold several complete images at once: separate layers, separate views, each with its own channels and its own compression. Some pixels refuse to hold a single value at all. A deep pixel carries a list of samples, each at its own depth: this much smoke in front, the actor behind it, the set behind him. Composite deep images, and the layers settle in depth order on their own — no hand-drawn mattes, no fringes where transparent things overlap. It is the difference between a photograph of the scene and a small database of it."

## Beat 4 — Squeezed Without Loss, and the Shape That Comes Back (clip: beat4.mp4)
"Files this rich would be unusable if they were also huge, so the format squeezes — carefully. Most of its compression is lossless: decode, and every number comes back exact. On grainy film scans the best of it is a wavelet scheme called Piz, which can bring a photographic frame down to between thirty-five and fifty-five percent of its raw size. Zip compression works sixteen scan lines at a time; plain run-length encoding serves flat artwork. The lossy shelf is smaller, and honest about its trade. B forty-four packs half data to a fixed forty-four percent of its size — the same size for every frame, which makes it fast enough to play back in real time. P X R twenty-four trims thirty-two-bit float channels down to twenty-four bits, and leaves half channels untouched. And DreamWorks later contributed D W A, a lossy scheme with a quality dial. On top of the format sits the working standard itself: Aces keeps its production images as half floats in E X R files — the Aces container is this format, wearing a name tag. The instinct behind the next episode is older than all of it. Years before Open E X R, the Radiance picture format was already sharing one exponent across three color channels. Remember that shape. It comes back — shrunk into a G P U texture. Where all the hardware gives you is an ordinary eight-bit texture and an alpha channel, you smuggle the range through in that shape instead. And that is where R G B M comes in."
