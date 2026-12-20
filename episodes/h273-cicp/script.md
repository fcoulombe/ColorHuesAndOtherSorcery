# Episode 33 — What is H.273 / CICP?
> Numbering: renumbered Dec 20, 2026 (sections refactor) — this is Episode 33 of 40; files/build-tools/sections.json is the authoritative order. Header remarks below date from production and may cite the numbering of their time.


Displayed as Episode 33. NEW episode (owner decision, Dec 8, 2026):
H.273 / CICP moved up from the reserved Episode 29 slot to Episode 21,
immediately after Episode 20 (swapchain — "a label, not a conversion"),
whose thesis this episode generalizes from the live display path to
files and streams. Source material: Ep10's held beat 6
(episodes/bt-standards/held-beat6-h273.md) — its core sentences
are woven into beats 2 and 3. Series is now 40 episodes; rainbow is 40.

Facts verified Dec 8, 2026 against the H.273 / ISO/IEC 23091-2 tables
(cicp.rs source, fileformats.org H.273 tables, Wikipedia CICP):
primaries 1 = BT.709, 9 = BT.2020, 12 = Display P3 (SMPTE EG 432-1);
transfer 13 = sRGB (IEC 61966-2-1), 16 = SMPTE ST 2084 (PQ),
18 = ARIB STD-B67 (HLG); matrix 0 = identity (RGB), 1 = BT.709,
9 = BT.2020 non-constant luminance; 2 = unspecified in all three
tables. Combos: sRGB = 1-13-0, HDR10 (BT.2100 PQ) = 9-16-9,
HLG = 9-18-9. Carriers: H.264/H.265 VUI, MP4 colr box (nclx),
AV1 color_config, PNG cICP chunk; video_full_range_flag rides
alongside the three numbers in the VUI / cICP.

Front-running check: every topic named (primaries, transfer
functions, matrices, BT.709, BT.2020, Display P3, sRGB, PQ, HLG,
HDR10, Y'CbCr matrices, the swapchain declaration) is covered by
Episodes 1–20. No displays/projectors/screens content.

## Beat 1 — The Labeling Problem

HEADER: The Labeling Problem

NARR:
"Every color episode so far has been about meaning. Primaries say what the
colors are. A transfer function says how light became numbers. A
matrix says how those numbers mix. But a picture that travels — a
video file, a stream, a photo — is just numbers in a box. Nothing in
the box says which primaries, which curve, which matrix. The swapchain
episode showed the display being told, live, at the swapchain. Files
cannot negotiate. So the meaning has to be written down, once, in a
form every player on earth reads the same way. That form is a
dictionary of numbers, and it is called H dot two seven three —
C I C P. Guess wrong, and the picture still plays. It just plays
wrong: the wrong red, the wrong brightness, and no error anywhere.
The numbers were fine. The label was missing."

DISPLAY:
Every color episode so far has been about meaning.
Primaries say what the colors are. A transfer function says how light became numbers. A matrix says how those numbers mix.
But a picture that travels — a video file, a stream, a photo — is just numbers in a box.
Nothing in the box says which primaries, which curve, which matrix.
The swapchain episode showed the display being told, live, at the swapchain. Files cannot negotiate.
So the meaning has to be written down, once, in a form every player on earth reads the same way.
That form is a dictionary of numbers, and it is called H.273 — CICP.
Guess wrong, and the picture still plays. It just plays wrong: the wrong red, the wrong brightness, and no error anywhere.
The numbers were fine. The label was missing.

VISUAL: a file box filled with a grid of bare numbers; three empty
label slots above it (Primaries / Transfer / Matrix) with question
marks; on the last lines the slots stay empty and the rendered image
beside the box shifts subtly wrong (red off, brightness off).

## Beat 2 — Three Numbers

HEADER: Three Numbers

NARR:
"H dot two seven three is not a way to make pictures at all: it is
the dictionary for labeling them. It gives every color choice a
number — three numbers, traveling together. The first names the
primaries: one is B T seven oh nine, nine is B T twenty twenty,
twelve is Display P three. The second names the transfer: thirteen
is s R G B, sixteen is P Q, and eighteen is H L G. The third names
the matrix: one for seven oh nine, nine for twenty twenty — and zero
when there is no matrix at all, plain R G B. Put them together and a
whole color pipeline fits in three digits. Nine, sixteen, nine is
H D R ten. One, thirteen, zero is s R G B."

DISPLAY:
H.273 is not a way to make pictures at all: it is the dictionary for labeling them.
It gives every color choice a number — three numbers, traveling together.
The first names the primaries: 1 is BT.709, 9 is BT.2020, 12 is Display P3.
The second names the transfer: 13 is sRGB, 16 is PQ, 18 is HLG.
The third names the matrix: 1 for BT.709, 9 for BT.2020 — and 0 when there is no matrix at all, plain RGB.
Put them together and a whole color pipeline fits in three digits.
9, 16, 9 is HDR10. 1, 13, 0 is sRGB.

CHIPS: "BT.709" on both spoken mentions, "BT.2020" on both,
"ST 2084" on "PQ" (sentence 4).

VISUAL: three columns headed Primaries / Transfer / Matrix; rows
land as spoken (1 → BT.709, 9 → BT.2020, 12 → Display P3;
13 → sRGB, 16 → PQ, 18 → HLG; 1 → BT.709, 9 → BT.2020, 0 → RGB);
closing assembly: two tag cards build digit by digit —
"9 · 16 · 9 = HDR10" and "1 · 13 · 0 = sRGB".

## Beat 3 — Where the Numbers Ride

HEADER: Where the Numbers Ride

NARR:
"Those three numbers ride inside the stream and the file. In H dot
two six four and H dot two six five, they sit in the V U I — the
video usability information tucked into the stream's header. In an
M P four, they sit in the colr box, in the form called n c l x.
A V one carries them in its color configuration, and even a P N G
can carry them now, in a chunk called c I C P. A fourth value tags
along: a flag for full range or limited range, because the same
numbers can span the whole scale, or sit inside it. And then there
is the value that causes all the trouble: two. In all three tables,
two means unspecified. No label at all."

DISPLAY:
Those three numbers ride inside the stream and the file.
In H.264 and H.265, they sit in the VUI — the video usability information tucked into the stream's header.
In an MP4, they sit in the colr box, in the form called nclx.
AV1 carries them in its color configuration, and even a PNG can carry them now, in a chunk called cICP.
A fourth value tags along: a flag for full range or limited range, because the same numbers can span the whole scale, or sit inside it.
And then there is the value that causes all the trouble: 2.
In all three tables, 2 means unspecified. No label at all.

VISUAL: a stream/file diagram — the tag "9 · 16 · 9" travels into
four carriers drawn in turn (H.264/H.265 VUI block, MP4 colr box,
AV1 color config, PNG cICP chunk); the range flag lands beside it;
final frame: a big "2" stamped UNSPECIFIED over an empty tag.

## Beat 4 — When the Label Is Wrong

HEADER: When the Label Is Wrong

NARR:
"Unspecified is where pictures go to be misunderstood. A player
handed no label does what players have always done: it guesses
by size — B T six oh one for standard definition, B T seven oh
nine for high definition. Show it B T twenty twenty numbers and it still
plays them — through the wrong primaries, the wrong curve, the wrong
matrix. H D R arrives looking flat and washed out. Saturated color
lands muted. Nothing crashes. The picture is just quietly wrong, and
the file cannot defend itself. That is why three small numbers
matter. They convert nothing — the swapchain lesson, one level down.
They testify. Nine, sixteen, nine: this is what I am. Play me as I
was meant to look."

DISPLAY:
Unspecified is where pictures go to be misunderstood.
A player handed no label does what players have always done: it guesses by size — BT.601 for standard definition, BT.709 for high definition.
Show it BT.2020 numbers and it still plays them — through the wrong primaries, the wrong curve, the wrong matrix.
HDR arrives looking flat and washed out. Saturated color lands muted.
Nothing crashes. The picture is just quietly wrong, and the file cannot defend itself.
That is why three small numbers matter.
They convert nothing — the swapchain lesson, one level down. They testify.
9, 16, 9: this is what I am. Play me as I was meant to look.

CHIPS: "BT.601", "BT.709" and "BT.2020" on their spoken mentions.

VISUAL: one image panel shown twice — left read as 9-16-9 (rich,
correct), right read as 709 (flat, washed, muted) — the SAME numbers
under both; closing frame: the tag "9 · 16 · 9" stamped onto the
file, and the correct rendering returns.
