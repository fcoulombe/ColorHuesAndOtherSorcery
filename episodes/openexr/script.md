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
closing look-back, BC6H only in the closing handoff. (Trim +
handoff fix, Dec 30, 2026: narration cut 790 → 657 words and
beat 4's close replaced with the corrected draft from
doc-review/ep50-openexr-script-draft-2026-12-20.md — RGBM is the
previous episode, BC6H the next; sentence counts now 7/6/9/17.) Facts are anchored in the
draft's Draft facts (Wikipedia "OpenEXR" traced to the OpenEXR
Technical Introduction, ILM's history page, the Academy Software
Foundation, and SMPTE ST 2065-4). Spoken forms per the approved
draft: "Piz" as a name, "B forty-four", "P X R twenty-four",
"D W A"; "H D R", "G P U", "R G B M", "Open E X R" and "E X R"
are letter-spaced for the TTS voice; panels.py carries the
display version for captions (HDR / GPU / RGBM / OpenEXR / EXR /
B44 / PXR24 / DWA / Rec.709 / ACES).

## Beat 1 — A Format from a Film Studio (clip: beat1.mp4)
"Half float needed a home on disk: a file storing light as a renderer produces it — linear, unclamped, stops to spare. It has one, designed around it: Open E X R. Industrial Light and Magic built it for its own pictures, starting in nineteen ninety-nine, and released it as open source in two thousand and three. The studio has reached for it on every production since. They gave it away, and the industry took it: it became the standard H D R file of film and visual effects, its creators picked up an Academy Award for technical achievement, and today the Academy Software Foundation looks after it. Why did a film studio's house format win? Because film needed both ends at once: the range of scanned film and rendered light, with fine steps where the eye looks."

## Beat 2 — As Many Channels as the Work Needs (clip: beat2.mp4)
"Half is a native pixel type here, next to thirty-two-bit float for channels that need more, like depth. A file is not limited to four channels: it carries as many named channels as needed — depth, motion vectors, mattes — mostly lossless. Each channel picks its type: half for color, float for depth, plain integers for labels like object I Ds. Channels group into layers by name — the beauty pass here, one light's contribution there — and a compositor can rebalance a layer without rendering again. The header is a notebook too: it can carry the camera's position, the day's color timing, a note naming which primaries its red, green and blue mean. Leave that note out, and readers assume Rec. seven oh nine."

## Beat 3 — Scan Lines, Tiles, and Deep Pixels (clip: beat3.mp4)
"The pixels can be laid out two ways. As scan lines: row after row, top to bottom, as a frame reads out. Or as tiles: a grid of small rectangles, so a program can jump straight to the patch it needs. A tiled file can carry smaller copies too — the whole mip chain, in the same file. Since two thousand and thirteen, one file can hold several images — each with its own channels and compression. Some pixels refuse to hold a single value. A deep pixel carries a list of samples, each at its own depth: smoke in front, the actor behind, the set behind him. Composite deep images, and layers settle in depth order — no hand-drawn mattes, no fringes where transparent things overlap. It is the difference between a photograph of the scene and a small database of it."

## Beat 4 — Squeezed Without Loss, and the Shape That Comes Back (clip: beat4.mp4)
"Files this rich would be unusable if huge, so the format squeezes — carefully. Most of its compression is lossless: decode, and every number comes back exact. On grainy film scans, its best is a wavelet scheme called Piz: frames come down to thirty-five to fifty-five percent of raw size. Zip works sixteen scan lines at a time; run-length serves flat artwork. The lossy shelf is smaller, and honest about its trade. B forty-four packs half data to a fixed forty-four percent — the same for every frame, fast enough for real-time playback. P X R twenty-four trims float channels down to twenty-four bits, and leaves half channels untouched. DreamWorks contributed D W A, a lossy scheme with a quality dial. On top sits the standard itself: Aces keeps its production images as half floats in E X R files — this format, wearing a name tag. The instinct behind the previous episode is older than all of it. Years before Open E X R, the Radiance picture format was already sharing one exponent across three color channels. Remember that shape. It came back — shrunk into a G P U texture. Where all the hardware gives you is an ordinary eight-bit texture and an alpha channel, you smuggle the range through in that shape instead. That was R G B M. This format never has to smuggle. The section's last word belongs to the range the hardware compresses itself — and that is where B C six H comes in."
