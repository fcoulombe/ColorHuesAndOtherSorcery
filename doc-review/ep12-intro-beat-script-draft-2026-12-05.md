# Episode 12 — What is Y′CbCr Matrix? — NEW INTRO BEAT — SCRIPT DRAFT (Dec 5, 2026)

DRAFT for the owner's approval. Not yet produced: no narration recorded,
no clips built, no production files touched. Written Dec 5, 2026 to the
owner's direction of the same day: the episode needs an introduction —
start by talking about converting RGB to YCbCr and using a matrix to do
so (Wikipedia has the formulas), THEN jump into the details of the
matrix. As produced, the episode opens mid-derivation with "Start with
the top row, because it is the one your eye wrote." — the matrix is
never presented before it is taken apart. This beat is the missing
presentation; if approved and produced it becomes the new beat 1, and
the current four beats follow unchanged.

What the current beat 1 already covers (so this intro does not
duplicate it): the Y-row weights recited (0.299 / 0.587 / 0.114) and
WHY they follow the eye's sensitivity — green dominates, blue barely
registers — then the matrix stated in passing, the inverse for going
back, and the warning that the coefficients come from the primaries of
the standard (601, 709, 2020). The intro therefore recites NO weights
and explains NO sensitivity: it presents the conversion as a whole —
the idea, the three formulas, the grid — and hands over.

Continuity: Episode 11 ended on the remap ("Twenty-four bits per
pixel become about twelve. Next time, we take the conversion itself
apart."). The intro's first sentence cashes that promise in one line —
the split, restated — and poses the question Ep11 left open: how do
you actually compute it? Beat 2 of this episode (Range — full vs TV)
owns everything about scaling the conversion into 8-bit code values;
the intro deliberately stays in the normalised form (see the
consistency note below) so it does not scoop beat 2.

Spoken-text rules applied: plain "YCbCr" spoken as "Y C b C r" (never
"Y prime"); numbers spoken the series way ("six oh one"); no
coefficients recited except none at all — every numeral lives on
screen; no gamut coordinates; no planning language. Narration as
drafted: 113 words, ≈45 s at the series' measured pace (Ep12 beat 1
as recorded runs 169 words / 69.13 s ≈ 2.44 words/s).

## New beat — The conversion is a matrix (would become beat 1)

Narration (verbatim candidate):

"Last time, we split the picture: one brightness channel, and two
color channels carrying only the differences. But how do you
actually compute Y C b C r from an R G B pixel? You multiply the
pixel by a matrix: three formulas, one for each output. The top one
adds the three channels in proportion, and that gives luma. The
other two take one channel, subtract the luma, and scale what is
left: blue minus brightness gives C b, red minus brightness gives
C r. Two constants from the standard's primaries set every number
in the grid. For six oh one, it looks like this. Nine numbers: that
is the whole conversion."

### The hand-off

The beat's last sentence leaves the numbered BT.601 matrix on
screen, settled. The current beat 1 then opens, unchanged:

"Start with the top row, because it is the one your eye wrote."

— which now has its referent: the top row is on screen, and "start
with" points at it. No bridging line is needed; the join is the
intro's final held frame becoming the current beat's first subject.

Continuity note for production (no change proposed here): the
current beat 1 says mid-beat "So the conversion is just a matrix.
Multiply the R G B pixel by a three by three matrix, and out come
Y, C b, and C r." With this intro in front of it, that line reads
as a recap rather than a reveal. It can stand as-is; whether to
trim it is a production-stage call for the owner, not taken in
this draft.

### Visual plan (per sentence; movement is the diagram animating)

1. "Last time, we split the picture: one brightness channel, and
   two color channels carrying only the differences."
   The split diagram in the series' existing language: a photo /
   pixel strip separates into one grey Y′ bar and two color bars
   (Cb, Cr) — the Ep11 visual recalled, nothing new invented.
2. "But how do you actually compute Y C b C r from an R G B pixel?"
   The three output bars hold, their values replaced by "?"; the
   R G B pixel row pulses once. The question is on screen, not
   just in the narration.
3. "You multiply the pixel by a matrix: three formulas, one for
   each output."
   An empty 3×3 grid assembles between the R′ G′ B′ column on the
   left and the Y′ Cb Cr column on the right, with × and = signs —
   the multiplication layout builds itself, cell by cell.
4. "The top one adds the three channels in proportion, and that
   gives luma."
   The first formula line appears beside the top row (general form,
   K R / K G / K B); the top row highlights; a sample pixel's three
   contributions grow under the row and sum into the Y′ bar.
5. "The other two take one channel, subtract the luma, and scale
   what is left: blue minus brightness gives C b, red minus
   brightness gives C r."
   The second and third formula lines appear (the difference
   forms); arrows loop back from the Y′ output into rows two and
   three, making the subtraction visible: B′ − Y′ lights as "blue
   minus brightness" is spoken, then R′ − Y′ for C r.
6. "Two constants from the standard's primaries set every number
   in the grid. For six oh one, it looks like this."
   Two chips land beside the grid — K R = 0.299, K B = 0.114 (with
   K G = 1 − K R − K B noted under them) — and the grid's symbols
   resolve into the BT.601 numbers: the exact matrix the current
   beat 1's matrix page displays, so the two pages match cell for
   cell.
7. "Nine numbers: that is the whole conversion."
   A pixel row flows through the numbered grid and out come the
   Y′ / Cb / Cr bars with values; the grid settles and holds —
   the frame the current beat 1's opening line then points into.

On-screen subsection title for the beat (production-stage detail):
the manuscript's subsection name for this material is the current
chapter title, "Conversion sRGB to Y'CbCr"; if this beat is
produced, which beat carries that title is settled at production,
not in this draft.

### On-screen formula block (exact text)

General form (appears first, beside the grid):

    Y′ = K R · R′ + K G · G′ + K B · B′        (K G = 1 − K R − K B)
    Cb = ½ · (B′ − Y′) / (1 − K B)
    Cr = ½ · (R′ − Y′) / (1 − K R)

BT.601 constants (the chips):

    K R = 0.299      K G = 0.587      K B = 0.114

The matrix (the grid's resolved state — identical to the matrix
the current beat 1 displays, from make_clips.py):

    [ Y′ ]   [  0.299    0.587    0.114 ]   [ R′ ]
    [ Cb ] = [ −0.169   −0.331    0.500 ] · [ G′ ]
    [ Cr ]   [  0.500   −0.419   −0.081 ]   [ B′ ]

## Consistency note — which convention, and why

The intro presents the NORMALISED matrix: inputs R′ G′ B′ in
0..1, Y′ in 0..1, Cb / Cr as signed differences centred on zero.
Three reasons, all internal to the episode:

1. It is the matrix the episode itself already shows. The current
   beat 1's matrix page (make_clips.py, MAT) displays exactly
   0.299 / 0.587 / 0.114; −0.169 / −0.331 / 0.500; 0.500 / −0.419 /
   −0.081, and the episode's own conversion math centres chroma
   on 0.5 in the same normalised form. An intro showing any other
   numbers would contradict the screen two minutes later.
2. Those rows are the general form with BT.601 constants
   substituted: ½ · (B′ − Y′) / (1 − K B) expands to −0.168736 /
   −0.331264 / +0.5 and ½ · (R′ − Y′) / (1 − K R) to +0.5 /
   −0.418688 / −0.081312 — the episode rounds them to three
   decimals. The intro's formulas and the episode's grid are one
   object at two precisions.
3. The offsets belong to beat 2. The digital studio-swing form
   (Y′ = 16 + 219·Y, Cb / Cr = 128 + 224·P) is precisely the
   "Range — full vs TV" material the next beat teaches. Putting
   16s and 128s in the intro would scoop it and break the
   episode's own order: matrix first, range second.

Rejected alternative: the differently-scaled JFIF presentation
found in some references (Cb row −0.14713 / −0.28886 / 0.436;
Cr row 0.615 / −0.51499 / −0.10001). Those coefficients scale the
two difference signals asymmetrically and match nothing the
episode displays; Wikipedia's current JPEG section itself prints
the −0.168736 / −0.331264 / 0.5 and 0.5 / −0.418688 / −0.081312
rows (with the +128 offset for 8-bit full-range code values),
which is the family the episode's grid belongs to.

## Draft facts (sources)

- General form — Y′ = K R · R′ + K G · G′ + K B · B′ with
  K R + K G + K B = 1; P B = ½ · (B′ − Y′) / (1 − K B);
  P R = ½ · (R′ − Y′) / (1 − K R); and the equivalent "color
  matrix": Wikipedia, "YCbCr", § RGB conversion (R'G'B' to
  Y′PbPr). The transformation is defined in ITU-T H.273,
  equations 32–33 (cited there).
- BT.601 constants K R = 0.299, K G = 0.587, K B = 0.114:
  Wikipedia, "YCbCr", § ITU-R BT.601 conversion. The same section
  derives the analogue rows (P B = −0.168736 · R′ − 0.331264 · G′
  + 0.5 · B′; P R = 0.5 · R′ − 0.418688 · G′ − 0.081312 · B′) and
  the digital studio-swing form ((Y′, Cb, Cr) = (16, 128, 128) +
  (219·Y, 224·P B, 224·P R)) — the latter deliberately held for
  beat 2.
- JPEG full-range equations (BT.601 coefficients, +128 chroma
  offset on 0–255 code values): Wikipedia, "YCbCr", § JPEG
  conversion (JFIF; ITU-T T.871).
- The episode's own displayed matrix and conversion constants:
  episodes/ep12-ycbcr-matrix/make_clips.py (MAT; the _cbn / _crn
  computation centred on 0.5). The intro's grid is that matrix,
  unchanged.
