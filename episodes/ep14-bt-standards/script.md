# Episode 14 — What is ITU Recommendations BT Standards?

Color Fundamental arc, Episode 14. Source: source.md in this folder (the Doc's
"Color Fundamental" tab, BT standards section incl. the primaries table),
paraphrased into spoken narration — never read verbatim.
Voice: Rueful Umbrella (avocado_v2:vd2_somber_umbrella), assembled at
atempo 0.92. Spaced / spelled spellings for TTS ("B T six oh one",
"Rec. seven oh nine"); panels.py carries the display version for captions.
Narration: 6 beats. (Restructured Nov 26, 2026: the four standards are told
as ONE combined family explanation across beats 3–4, with the package's
non-color contents — resolution, frame rates, scanning, bit depth — made
explicit; BT.1886 and H.273/CICP were split into separate beats 5 and 6
because they are too different to share a slide.)

## Beat 1 — ITU-R Recommendations (clip: beat1.mp4)
"These standards have an author, and it helps to meet it first. The I T U is the International Telecommunication Union, the United Nations agency for communication technology. Its radiocommunication sector, the I T U R, publishes Recommendations: formal documents, each with a series and a number, defining how broadcasting is supposed to work. The B T series is the television series. Rec. seven oh nine, Recommendation B T seven oh nine, is the document that fixed the colors of H D T V. Rec. twenty twenty is its successor for ultra high definition, with a far wider gamut. So a B T number is not a color space by itself: it is the address of the document that defines one. And these documents are not loose suggestions: they pin down the numbers everyone must agree on, so a program made anywhere plays correctly everywhere."

## Beat 2 — One picture: the triangle (clip: beat2.mp4)
"Every standard here can be drawn as one picture. Take the map of all visible colors: the chromaticity diagram. A standard picks three primaries, a red, a green, and a blue, and joins them into a triangle. That triangle is the gamut: every color the system can reproduce lives inside it. And one thing never changes: the white point, D sixty-five, the daylight white sitting in the middle. Standards differ because their triangles differ."

## Beat 3 — Rec.601 and Rec.709 (clip: beat3.mp4)
"But a standard is more than its triangle: it is a whole package. It pins down the primaries and the white point, and also the resolution, the frame rates, the scanning, the bit depth, and how colors become numbers. Rec. six oh one, from nineteen eighty-two, turned analog television into digital video: seven twenty across, four eighty-six or five seventy-six lines, interlaced, twenty-five or just under thirty frames a second. Rec. seven oh nine, in the nineteen nineties, rebuilt it for high definition: nineteen twenty by ten eighty, sixteen by nine, progressive, frame rates from twenty-four to sixty. Its triangle grows slightly, on the same D sixty-five. And the twist: s R G B uses exactly the same primaries and white point, so H D colors are also the web's colors."

## Beat 4 — Rec.2020 and Rec.2100 (clip: beat4.mp4)
"Rec. twenty twenty, from twenty twelve, takes the package to ultra high definition: four K and eight K pictures, progressive only, ten or twelve bits deep, frame rates up to one hundred and twenty. And the triangle leaps: all three primaries sit on the edge of the visible map itself, single wavelengths of pure color. Rec. twenty-one hundred, from twenty sixteen, keeps that wide gamut and that frame-rate range, and changes the one thing left: how brightness is encoded. Out goes the old gamma curve; in come P Q and H L G, two transfer functions built for high dynamic range. That is H D R television, and the pattern is the point: every generation keeps the shape of the package, and widens every number in it."

## Beat 5 — BT.1886 (clip: beat5.mp4)
"One piece Rec. seven oh nine left open: what the display itself does with the signal. B T eighteen eighty-six, from twenty eleven, filled that gap: it is the reference display curve for standard dynamic range. Roughly a gamma of two point four, with a small offset at black: the response of the old C R T studio monitors, written down so every screen aims at the same target. It says nothing about color at all: purely how brightness in becomes brightness out."

## Beat 6 — H.273 / CICP (clip: beat6.mp4)
"The last document is not a way to make pictures at all: it is the dictionary for labelling them. H dot two seven three, known as C I C P, gives every color choice a number: which primaries, which transfer, which matrix. Those three numbers ride inside the stream and the file, in H dot two six four, H dot two six five, and the codecs that followed. So a player knows whether the numbers mean six oh one, seven oh nine, or twenty twenty, and shows the picture as it was meant to look."
